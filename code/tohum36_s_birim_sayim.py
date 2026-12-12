"""KS-36: toplama ekseninin dolma hızı; bkz. audit/ks36-protocol-2026-12-13.md."""
import hashlib, json, platform, sys
from datetime import datetime, timezone
from math import gcd, log
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks36-results" / "results.json"
PROT = ROOT / "audit" / "ks36-protocol-2026-12-13.md"
PR = [2, 3, 5, 7, 11, 13]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

def units(P, B):
    S = [1]
    for p in P:
        S = [s * p ** k for s in S for k in range(80) if s * p ** k <= B]
    return np.array(sorted(S), dtype=np.int64)

def rad(n):
    r = 1
    for p in PR:
        if n % p == 0: r *= p
    return r

def count(P, B):
    U = units(P, B); sols = []
    for i, x in enumerate(U):
        y = U[i:]; y = y[x + y <= B]
        z = x + y
        j = np.searchsorted(U, z); j[j >= len(U)] = len(U) - 1
        hit = y[U[j] == z]
        for yy in hit:
            if gcd(int(x), int(yy)) == 1: sols.append((int(x), int(yy), int(x + yy)))
    return sols, len(U)

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "numpy": np.__version__, "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__))}
    g1 = sorted(count([2, 3], 10**10)[0]) == [(1, 1, 2), (1, 2, 3), (1, 3, 4), (1, 8, 9)]
    g2 = len(count([2, 3, 5], 10**9)[0]) == 17
    res["gate"] = {"G1": bool(g1), "G2": bool(g2)}
    if not (g1 and g2):
        OUT.write_text(json.dumps(res, indent=2)); print(res); return
    rows = []
    for k in range(2, 7):
        s, nu = count(PR[:k], 10**10); s2, nu2 = count(PR[:k], 10**11)
        best = max(s, key=lambda t: log(t[2]) / log(rad(t[0] * t[1] * t[2])))
        rows.append({"k": k, "N_B": len(s), "N_B2": len(s2), "units_B": nu, "ratio": len(s2) / len(s) - 1,
                     "best_quality": [best, log(best[2]) / log(rad(best[0] * best[1] * best[2]))]})
        print(rows[-1], flush=True)
    k = np.array([r["k"] for r in rows]); L = np.log([r["N_B"] for r in rows])
    slope = float(np.polyfit(k, L, 1)[0])
    c, cov = np.polyfit(k, L, 2, cov=True)
    res.update({"rows": rows, "slope": slope, "P1": slope <= 2, "c2": float(c[0]), "c2_se": float(np.sqrt(cov[0, 0])),
                "P2": bool(abs(c[0]) <= 3 * np.sqrt(cov[0, 0])), "bound_dependent": any(r["ratio"] > 0.05 for r in rows),
                "logN_over_k": [float(l / kk) for l, kk in zip(L, k)]})
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps({x: res[x] for x in ("gate", "slope", "P1", "c2", "c2_se", "P2", "bound_dependent", "logN_over_k")}, indent=1))

if __name__ == "__main__":
    main()
