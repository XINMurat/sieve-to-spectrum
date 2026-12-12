"""KS-52 (gösteri): x ↦ −1/x eklenince boşluk açılır; bkz. audit/ks52-protocol-2026-12-13.md."""
import hashlib, json, platform
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import eigsh
from sympy import primerange
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks52-results" / "results.json"
PROT = ROOT / "audit" / "ks52-protocol-2026-12-13.md"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

def gap(perms, n):
    x = np.arange(n); rows, cols = [], []
    for s in perms: rows += [x, s]; cols += [s, x]
    A = sp.csr_matrix((np.ones(2 * len(perms) * n), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n)) / (2 * len(perms))
    ev = eigsh(A, k=2, which="LA", return_eigenvectors=False, tol=1e-10)
    return float(1 - np.sort(ev)[0])

def p1maps(P):
    INF = P; x = np.arange(P + 1)
    T = np.where(x == INF, INF, (x + 1) % P)
    S = np.empty(P + 1, dtype=np.int64); S[0] = INF; S[INF] = 0
    for v in range(1, P): S[v] = (-pow(v, -1, P)) % P
    D = lambda a: np.where(x == INF, INF, (a * x) % P)
    return T, S, D(2), D(3)

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__)), "rows": []}
    for P in primerange(101, 5001):
        x = np.arange(P)
        a = gap([(x + 1) % P, (2 * x) % P, (3 * x) % P], P)
        T, S, D2, D3 = p1maps(P)
        b = gap([T, S], P + 1)
        c = gap([T, D2, D3, S], P + 1)
        res["rows"].append({"P": int(P), "A": a, "B": b, "C": c})
    R = res["rows"]; out = {}
    for k in "ABC":
        lo = np.median([r[k] for r in R if r["P"] <= 500]); hi = np.median([r[k] for r in R if r["P"] >= 2500])
        ex = np.polyfit(np.log([r["P"] for r in R]), np.log([r[k] for r in R]), 1)[0]
        out[k] = {"median_lo": float(lo), "median_hi": float(hi), "ratio": float(hi / lo), "exponent": float(ex)}
    k51 = json.loads((ROOT / "audit/ks51-results/results.json").read_text(encoding="utf-8"))
    G = abs(out["A"]["median_lo"] - k51["median_gap_101_500"]) < 1e-8 and abs(out["A"]["median_hi"] - k51["median_gap_2500_5000"]) < 1e-8
    D1 = all(out[k]["ratio"] >= 0.8 for k in "BC"); D2 = all(out[k]["exponent"] > -0.05 for k in "BC")
    res.update({"arms": out, "G": bool(G), "D1": bool(D1), "D2": bool(D2)})
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("arms", "G", "D1", "D2")}, indent=1))

if __name__ == "__main__":
    main()
