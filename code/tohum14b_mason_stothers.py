"""KS-14b: 𝔽_p[t]'de abc (Mason–Stothers) çarpım tablosu eleğiyle; bkz. audit/ks14b-protocol-2026-12-11.md."""
import hashlib
import json
import platform
from datetime import datetime, timezone
from math import log
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks14b-results" / "results.json"
PROTOCOL = ROOT / "audit" / "ks14b-protocol-2026-12-11.md"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def mobius(n):
    r, p = 1, 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            r = -r
        p += 1
    return -r if n > 1 else r


def run_field(p, D):
    M = p ** (D + 1)
    codes = np.arange(M)
    dig = np.stack([(codes // p**i) % p for i in range(D + 1)], axis=1)  # dig[h, i] = t^i katsayısı
    nz = dig != 0
    deg = np.where(nz.any(1), D - np.argmax(nz[:, ::-1], axis=1), -1)
    lead = dig[codes, np.maximum(deg, 0)]
    pw = p ** np.arange(D + 1)

    def mul(f, gs):  # f: rakam vektörü, gs: rakam matrisi -> çarpım kodları (derece <= D varsayılır)
        out = np.zeros((len(gs), D + 1), dtype=np.int64)
        for i, fi in enumerate(f):
            if fi:
                out[:, i:] += fi * gs[:, : D + 1 - i]
        return (out % p) @ pw

    spf = np.full(M, -1)
    quot = np.full(M, -1)
    words = (M + 63) // 64
    irr = []
    for k in range(1, D + 1):
        for f in np.nonzero((deg == k) & (lead == 1))[0]:
            if spf[f] != -1:
                continue
            irr.append(int(f))
            g = np.nonzero((deg >= 0) & (deg <= D - k))[0]
            h = mul(dig[f], dig[g])
            fresh = spf[h] == -1
            spf[h[fresh]] = f
            quot[h[fresh]] = g[fresh]
    idx = {f: i for i, f in enumerate(irr)}
    W = (len(irr) + 63) // 64
    mask = np.zeros((M, W), dtype=np.uint64)
    drad = np.zeros(M, dtype=np.int64)
    ok_factor = True
    for h in range(1, M):
        x, prod, fs = h, None, set()
        while deg[x] > 0:
            fs.add(int(spf[x]))
            prod = dig[spf[x]] if prod is None else np.convolve(prod, dig[spf[x]])[: D + 1] % p
            x = quot[x]
        unit = dig[x]  # derece 0: sabit
        prod = unit if prod is None else np.convolve(prod, unit)[: D + 1] % p
        if not np.array_equal(np.pad(prod, (0, D + 1 - len(prod))), dig[h]):
            ok_factor = False
        for f in fs:
            mask[h, idx[f] // 64] |= np.uint64(1) << np.uint64(idx[f] % 64)
        drad[h] = sum(int(deg[f]) for f in fs)
    gauss = {n: sum(1 for f in irr if deg[f] == n) == sum(mobius(d) * p ** (n // d) for d in range(1, n + 1) if n % d == 0) // n
             for n in range(1, D + 1)}
    dz = ~(((dig[:, 1:] * (np.arange(1, D + 1) % p)) % p) != 0).any(1)  # türev sıfır mı
    viol_B1 = viol_B2 = tight = n_B1 = n_B2 = 0
    qF_max = 0.0
    for a in range(1, M):
        b = np.arange(a + 1, M)
        c = ((dig[a] + dig[b]) % p) @ pw
        keep = c != 0
        b, c = b[keep], c[keep]
        cop = ~((mask[a] & mask[b]) != 0).any(1)
        b, c = b[cop], c[cop]
        mdeg = np.maximum(np.maximum(deg[a], deg[b]), deg[c])
        dr = drad[a] + drad[b] + drad[c]
        allz = dz[a] & dz[b] & dz[c]
        v = mdeg > dr - 1
        n_B1 += int((~allz).sum())
        viol_B1 += int((v & ~allz).sum())
        n_B2 += int(allz.sum())
        viol_B2 += int((v & allz).sum())
        tight += int(((mdeg == dr - 1) & ~allz).sum())
        good = ~allz & (dr > 0)
        if good.any():
            qF_max = max(qF_max, float((mdeg[good] / dr[good]).max()))
    return {
        "p": p, "D": D, "irreducibles": len(irr),
        "gate": {"G1_gauss_counts": all(gauss.values()), "G2_factorisations_multiply_back": ok_factor},
        "B1_triples": n_B1, "B1_violations": viol_B1, "B1_passed": viol_B1 == 0,
        "B2_triples_all_pth_powers": n_B2, "B2_violations": viol_B2, "B2_passed_as_control": viol_B2 > 0,
        "B3_qF_max": qF_max, "B3_passed": qF_max < 1,
        "tight_share": tight / n_B1 if n_B1 else None,
    }


def integer_share_q_gt_1(N=10_000):
    rad = np.ones(N + 1, dtype=np.int64)
    seen = np.zeros(N + 1, dtype=bool)
    for q in range(2, N + 1):
        if not seen[q]:
            seen[q::q] = True
            rad[q::q] *= q
    tot = big = 0
    for c in range(3, N + 1):
        a = np.arange(1, (c + 1) // 2)
        b = c - a
        a, b = a[np.gcd(a, b) == 1], b[np.gcd(a, b) == 1]
        r = rad[a] * rad[b] * rad[c]
        tot += len(a)
        big += int((c > r).sum())
    return {"coprime_triples": tot, "q_gt_1": big, "share": big / tot}


def main():
    fields = [run_field(2, 10), run_field(3, 6)]
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(), "numpy": np.__version__,
           "protocol_sha256": sha(PROTOCOL), "script_sha256": sha(Path(__file__)),
           "fields": fields, "integers_KS13_side": integer_share_q_gt_1()}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
