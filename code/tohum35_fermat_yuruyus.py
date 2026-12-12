"""KS-35: sabit tabanın Fermat bölümleri bütün asallar boyunca; bkz. audit/ks35-protocol-2026-12-13.md."""
import hashlib, json, platform, sys
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
from scipy import stats
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum18_acik_noktalar import primes_upto  # noqa: E402
OUT = ROOT / "audit" / "ks35-results" / "results.json"
PROT = ROOT / "audit" / "ks35-protocol-2026-12-13.md"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
q = lambda a, p: ((pow(a, p - 1, p * p) - 1) // p) % p

def maxz(u, idx, n):
    S = np.cumsum(u - 0.5)
    return float(np.max(np.abs(S[idx] / np.sqrt(n / 12))))

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "numpy": np.__version__, "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__))}
    P = np.array([int(p) for p in primes_upto(10**7) if p >= 5])
    rng = np.random.default_rng(7); ok = True
    for _ in range(500):
        p = int(rng.choice(P)); a, b = (int(x) for x in rng.integers(2, 10**6, 2))
        if a % p and b % p: ok &= q(a * b, p) == (q(a, p) + q(b, p)) % p
    gate = ok and q(2, 1093) == 0 and q(2, 3511) == 0 and q(3, 11) == 0
    res["gate"] = bool(gate)
    if not gate:
        OUT.write_text(json.dumps(res, indent=2)); print(res); return
    U = {a: np.array([q(a, int(p)) / p for p in P]) for a in (2, 3)}
    X = np.logspace(3, 7, 20)
    idx = np.searchsorted(P, X, side="right") - 1
    n = idx + 1
    ctrl = np.array([maxz(np.random.default_rng(s).random(len(P)), idx, n) for s in range(200)])
    lo, hi = np.percentile(ctrl, [1, 99])
    out = {}
    for a in (2, 3):
        mz = maxz(U[a], idx, n)
        S = np.cumsum(U[a] - 0.5)
        out[a] = {"max_abs_z": mz, "P1": bool(lo <= mz <= hi), "ks_p": float(stats.kstest(U[a], "uniform").pvalue),
                  "zeros": [int(p) for p, u in zip(P, U[a]) if u == 0], "S_final": float(S[-1]),
                  "z_path": [float(v) for v in S[idx] / np.sqrt(n / 12)]}
        out[a]["P3"] = out[a]["ks_p"] > 0.01
    r = float(np.corrcoef(U[2], U[3])[0, 1])
    cc = np.array([np.corrcoef(*np.random.default_rng(1000 + s).random((2, len(P))))[0, 1] for s in range(200)])
    clo, chi = np.percentile(cc, [1, 99])
    res.update({"n_primes": int(len(P)), "ctrl_maxz_band": [float(lo), float(hi)], "a2": out[2], "a3": out[3],
                "corr_23": r, "corr_band": [float(clo), float(chi)], "P2": bool(clo <= r <= chi)})
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")
    for a in (2, 3):
        o = out[a]; print(a, round(o["max_abs_z"], 3), o["P1"], round(o["ks_p"], 3), o["P3"], o["zeros"], round(o["S_final"], 1))
    print("band", lo, hi, "corr", r, clo, chi, res["P2"])

if __name__ == "__main__":
    main()
