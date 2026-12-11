"""KS-15: tablo türevi ve toplamsallık kusuru; bkz. audit/ks15-protocol-2026-12-11.md."""
import hashlib
import json
import platform
from datetime import datetime, timezone
from fractions import Fraction
from math import gcd, log
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks15-results" / "results.json"
PROTOCOL = ROOT / "audit" / "ks15-protocol-2026-12-11.md"
N = 10_000


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def tables(m):
    """Çarpım tablosu eleğinden rad ve aritmetik türev."""
    rad = np.ones(m + 1, dtype=np.int64)
    der = [Fraction(0)] * (m + 1)  # n′/n = Σ e_p/p
    seen = np.zeros(m + 1, dtype=bool)
    for p in range(2, m + 1):
        if not seen[p]:
            seen[p::p] = True
            rad[p::p] *= p
            pk = p
            while pk <= m:
                for k in range(pk, m + 1, pk):
                    der[k] += Fraction(1, p)
                pk *= p
    d = np.array([int(der[n] * n) for n in range(m + 1)], dtype=np.int64)
    return rad, d


# --- 𝔽₂[t]: polinomlar bit tamsayıları ---
def pmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a <<= 1
        b >>= 1
    return r


def pmod(a, b):
    db = b.bit_length()
    while a and a.bit_length() >= db:
        a ^= b << (a.bit_length() - db)
    return a


def pdiv(a, b):
    q, db = 0, b.bit_length()
    while a and a.bit_length() >= db:
        s = a.bit_length() - db
        q |= 1 << s
        a ^= b << s
    return q


def pgcd(a, b):
    while b:
        a, b = b, pmod(a, b)
    return a


def pder(a):  # tek kuvvetlerin katsayıları bir aşağı kayar
    return (a >> 1) & int("01" * 32, 2)


def f2_control(D=8):
    M = 1 << (D + 1)
    irr = [f for f in range(2, M) if all(pmod(f, g) for g in range(2, f) if g.bit_length() <= (f.bit_length() + 1) // 2 + 1 and g.bit_length() < f.bit_length())]

    def rad(f):
        r = 1
        for g in irr:
            if g.bit_length() > f.bit_length():
                break
            if pmod(f, g) == 0:
                r = pmul(r, g)
        return r

    R = [0] + [rad(f) for f in range(1, M)]
    checked = bad = 0
    for a in range(1, M):
        for b in range(a + 1, M):
            c = a ^ b
            if c == 0 or pgcd(a, b) != 1:
                continue
            W = pmul(pder(a), b) ^ pmul(a, pder(b))
            Pc = pdiv(c, R[c])
            if W == 0 or Pc == 1:
                continue
            checked += 1
            if pgcd(W, Pc).bit_length() != Pc.bit_length():
                bad += 1
    return {"triples_checked": checked, "kappa_not_1": bad, "passed": checked > 0 and bad == 0}


def main():
    rad, d = tables(N)
    P = np.arange(N + 1) // np.maximum(rad, 1)
    g1 = all(d[n] % P[n] == 0 for n in range(1, N + 1))
    g2 = all(d[m * n] == d[m] * n + m * d[n] for m in range(1, 101) for n in range(1, 101) if m * n <= N)
    g4 = f2_control()
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(), "numpy": np.__version__,
           "protocol_sha256": sha(PROTOCOL), "script_sha256": sha(Path(__file__))}
    g3 = True
    tot = nz = 0
    kap, rho, rho_hi, hi = [], [], [], []
    for c in range(3, N + 1):
        a = np.arange(1, (c + 1) // 2)
        b = c - a
        k = np.gcd(a, b) == 1
        a, b = a[k], b[k]
        delta = d[c] - d[a] - d[b]
        Wab = d[a] * b - a * d[b]
        Wac = d[a] * c - a * d[c]
        g3 &= bool(np.all(Wab - Wac == a * delta))
        tot += len(a)
        nz += int((delta != 0).sum())
        den = np.abs(d[a]) + np.abs(d[b]) + abs(d[c])
        r = np.where(den > 0, np.abs(delta) / np.maximum(den, 1), 0.0)
        rho.append(r)
        q = np.log(c) / np.log((rad[a] * rad[b] * rad[c]).astype(np.float64))
        if P[c] > 1:
            g = np.gcd(np.abs(Wab), P[c])
            kap.append(np.log(g) / log(P[c]))
        for i in np.nonzero(q > 1.2)[0]:
            kk = float(log(gcd(abs(int(Wab[i])), int(P[c]))) / log(P[c])) if P[c] > 1 else None
            hi.append({"a": int(a[i]), "b": int(b[i]), "c": c, "q": float(q[i]), "delta": int(delta[i]),
                       "rho": float(r[i]), "kappa": kk})
            rho_hi.append(float(r[i]))
    kap = np.concatenate(kap)
    rho = np.concatenate(rho)
    kap_hi = [h["kappa"] for h in hi if h["kappa"] is not None]
    gate = {"G1_P_divides_derivative": g1, "G2_leibniz": g2, "G3_wronskian_identity": g3, "G4_F2_positive_control": g4}
    gate["passed"] = g1 and g2 and g3 and g4["passed"]
    res["instrument_gate"] = gate
    if gate["passed"]:
        res |= {
            "N": N, "triples": tot,
            "checks": [
                {"name": "T1_delta_nonzero_share", "share": nz / tot, "passed": nz / tot >= 0.999},
                {"name": "T2_median_kappa", "median": float(np.median(kap)), "n": int(len(kap)), "passed": float(np.median(kap)) < 0.5},
                {"name": "T3_rho_median_lower_for_q_gt_1.2", "median_hi": float(np.median(rho_hi)), "median_all": float(np.median(rho)),
                 "passed": float(np.median(rho_hi)) < float(np.median(rho))},
            ],
            "descriptive": {
                "kappa_share_eq_1": float((kap > 1 - 1e-12).mean()), "kappa_share_eq_0": float((kap < 1e-12).mean()),
                "kappa_hi_values": kap_hi, "q_gt_1.2_triples": sorted(hi, key=lambda h: -h["q"]),
                "delta_zero_triples": tot - nz,
            },
        }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k != "descriptive"}, indent=2))
    if "descriptive" in res:
        dsc = res["descriptive"]
        print({k: dsc[k] for k in ("kappa_share_eq_1", "kappa_share_eq_0", "delta_zero_triples")})
        for h in dsc["q_gt_1.2_triples"]:
            print(h)


if __name__ == "__main__":
    main()
