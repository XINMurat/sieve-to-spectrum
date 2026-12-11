"""KS-16: r = 1 + ε moiré bantları ve asal indisler; bkz. audit/ks16-protocol-2026-12-11.md."""
import hashlib
import json
import platform
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks16-results" / "results.json"
PROTOCOL = ROOT / "audit" / "ks16-protocol-2026-12-11.md"
N = 20_000
EPS = [0.01, 0.007, 0.00707107, 0.003, 0.0013]
TOL = 0.02
C2 = 0.6601618158468696


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def prime_mask(m):
    s = np.ones(m + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(m**0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return s


def r_conv(pm):
    f = pm.astype(np.float64)
    L = 1 << int(np.ceil(np.log2(2 * len(f))))
    r = np.fft.irfft(np.fft.rfft(f, L) ** 2, L)[: 2 * len(f) - 1]
    return np.rint(r).astype(np.int64)  # r[s] = sıralı asal çift sayısı


def near(dev):
    return np.abs(dev - np.round(dev)) < TOL


def band(eps, s):
    return near(eps * (s - 1) + eps**2)


def hl(smax, pm):
    out = np.zeros(smax + 1)
    primes = np.nonzero(pm)[0]
    sing = np.ones(smax + 1)
    for p in primes[1:]:
        if p > smax:
            break
        sing[p::p] *= (p - 1) / (p - 2)
    for s in range(100, smax + 1, 2):
        t = np.linspace(2, s - 2, 401)
        out[s] = 2 * C2 * sing[s] * np.trapezoid(1 / (np.log(t) * np.log(s - t)), t)
    return out


def main():
    pm = prime_mask(N)
    r = r_conv(pm)
    # G1
    n1 = 2000
    i = np.arange(1, n1 + 1)[:, None]
    j = np.arange(1, n1 + 1)[None, :]
    cells = near(0.01 * (i + j - 1) + 0.01**2) & pm[1 : n1 + 1][:, None] & pm[1 : n1 + 1][None, :]
    ss = np.arange(2, 2 * n1 + 1)
    r_small = r_conv(pm[: n1 + 1])
    g1 = int(cells.sum()) == int(r_small[ss][band(0.01, ss)].sum())
    # G2
    g2 = all(r[s] == sum(1 for a in range(2, s - 1) if pm[a] and pm[s - a]) for s in range(4, 2001))
    # G3
    i3 = np.arange(1, 301)[:, None]
    j3 = np.arange(1, 301)[None, :]
    e = 0.01
    g3 = bool(np.array_equal(near((i3 + e) * (j3 + e) - (i3 * j3 + e)), near(e * (i3 + j3 - 1) + e**2)))
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(), "numpy": np.__version__,
           "protocol_sha256": sha(PROTOCOL), "script_sha256": sha(Path(__file__)),
           "instrument_gate": {"G1_reduction_identity": g1, "G2_fft_equals_brute": g2, "G3_deviation_formula": g3,
                               "passed": g1 and g2 and g3}}
    if res["instrument_gate"]["passed"]:
        H = hl(N, pm)
        s_all = np.arange(100, N + 1)
        rng = np.random.default_rng(0)
        per, ok = [], True
        allshare = r[s_all].sum() / (len(s_all) * 0 + (s_all - 1).sum())
        for eps in EPS:
            B = s_all[band(eps, s_all)]

            def rho(S):
                S = S[(S >= 100) & (S <= N)]
                return float((r[S] - H[S]).sum() / H[S].sum())

            obs = rho(B)
            tmax = 2 * int(np.ceil(1 / eps))
            null = np.array([rho(B + t) for t in 2 * rng.integers(1, tmax // 2 + 1, 200)])
            lo, hi = np.percentile(null, [1, 99])
            inside = bool(lo <= obs <= hi)
            ok &= inside
            per.append({"eps": eps, "band_size": int(len(B)), "odd_share": float((B % 2).mean()), "rho": obs,
                        "null_p1": float(lo), "null_p99": float(hi), "null_percentile_of_obs": float((null < obs).mean() * 100),
                        "inside": inside,
                        "prime_pair_share_band": float(r[B].sum() / (B - 1).sum()), "prime_pair_share_all": float(allshare)})
        res |= {"N": N, "tol": TOL, "checks": [{"name": "P1_no_extra_information", "passed": ok}], "per_eps": per}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
