"""KS-51: afin graf x↦x±1, 2^{±1}x, 3^{±1}x mod P; bkz. audit/ks51-protocol-2026-12-13.md."""
import hashlib, json, platform
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh
from sympy import primerange, n_order
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks51-results" / "results.json"
PROT = ROOT / "audit" / "ks51-protocol-2026-12-13.md"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

def gap(perms, P):
    rows, cols = [], []
    x = np.arange(P)
    for s in perms:
        rows += [x, s]; cols += [s, x]
    A = sp.csr_matrix((np.ones(2 * len(perms) * P), (np.concatenate(rows), np.concatenate(cols))), shape=(P, P)) / (2 * len(perms))
    ev = eigsh(A, k=2, which="LA", return_eigenvectors=False, tol=1e-10)
    return float(1 - np.sort(ev)[0])

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__)), "rows": []}
    for P in primerange(101, 5001):
        x = np.arange(P)
        g = gap([(x + 1) % P, (2 * x) % P, (3 * x) % P], P)
        rng = np.random.default_rng(P)
        gr = gap([rng.permutation(P) for _ in range(3)], P)
        res["rows"].append({"P": int(P), "gap": g, "gap_random": gr, "ord2": int(n_order(2, P)), "ord3": int(n_order(3, P))})
    R = res["rows"]
    lo = np.median([r["gap"] for r in R if r["P"] <= 500]); hi = np.median([r["gap"] for r in R if r["P"] >= 2500])
    ctrl = float(np.median([r["gap_random"] for r in R if r["P"] >= 1000]))
    y = np.log([r["gap"] for r in R])
    X = np.column_stack([np.ones(len(R)), np.log([r["ord2"] for r in R]), np.log([r["ord3"] for r in R]), np.log([r["P"] for r in R])])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None); r2 = 1 - np.sum((y - X @ beta) ** 2) / np.sum((y - y.mean()) ** 2)
    res.update({"median_gap_101_500": float(lo), "median_gap_2500_5000": float(hi), "ratio": float(hi / lo),
                "control_median": ctrl, "G": bool(abs(ctrl - (1 - 2 * 5 ** 0.5 / 6)) <= 0.05),
                "P1": bool(hi >= 0.5 * lo), "R2": float(r2), "beta": beta.tolist(), "P2": bool(r2 <= 0.5),
                "gap_vs_random_median": float(np.median([r["gap"] / r["gap_random"] for r in R]))})
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print({k: res[k] for k in ("median_gap_101_500", "median_gap_2500_5000", "ratio", "control_median", "G", "P1", "R2", "beta", "P2", "gap_vs_random_median")})

if __name__ == "__main__":
    main()
