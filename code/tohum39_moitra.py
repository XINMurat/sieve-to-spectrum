"""KS-39: Moitra ayrımı ve KS-28 ıskası; bkz. audit/ks39-protocol-2026-12-13.md."""
import hashlib, json, platform, sys
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import mpmath
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum18_acik_noktalar import mangoldt  # noqa: E402
OUT = ROOT / "audit" / "ks39-results" / "results.json"
PROT = ROOT / "audit" / "ks39-protocol-2026-12-13.md"
X = 10**7; N = 2048; TOL = 0.02
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
Z = np.array([float(mpmath.zetazero(k).imag) for k in range(1, 201)])
u = np.linspace(np.log(100), np.log(X), N); du = u[1] - u[0]

def pencil(y, L, M):
    Y = np.array([y[i:i + L + 1] for i in range(N - L)])
    _, _, Vh = np.linalg.svd(Y, full_matrices=False)
    V = Vh[:M].conj().T
    lam = np.linalg.eigvals(np.linalg.pinv(V[:-1]) @ V[1:])
    return np.angle(lam) / du

def err(g, t):
    g = g[g > 0]
    return float(np.min(np.abs(g - t)))

def synth(K):
    rng = np.random.default_rng(0)
    return sum(-2 * np.real(np.exp(1j * g * u) / (0.5 + 1j * g)) for g in Z[:K]) + rng.normal(0, 0.02, N)

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "numpy": np.__version__, "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__))}
    # Part A
    s30 = synth(30); rows = []
    for L in (N // 8, N // 6, N // 4, N // 3, N // 2):
        g = pencil(s30, L, 60)
        e = [err(g, t) for t in Z[:30]]
        for k in range(29):
            r = (Z[k + 1] - Z[k]) * (L + 1) * du / (2 * np.pi)
            rows.append({"L": L, "k": k + 1, "r": float(r), "split": bool(e[k] <= TOL and e[k + 1] <= TOL)})
    hi = [x for x in rows if x["r"] >= 1.2]; lo = [x for x in rows if x["r"] < 0.8]
    mid = [x for x in rows if 0.8 <= x["r"] < 1.2]
    A1 = all(x["split"] for x in hi)
    A2 = (sum(not x["split"] for x in lo) >= len(lo) / 2) if lo else None
    res["A"] = {"rows": rows, "A1": bool(A1), "A2": A2, "n_hi": len(hi), "n_lo": len(lo),
                "lo_not_split": sum(not x["split"] for x in lo),
                "mid_split": f"{sum(x['split'] for x in mid)}/{len(mid)}"}
    # Part B
    psi = np.cumsum(mangoldt(X))
    y = (psi[np.floor(np.exp(u)).astype(np.int64)] - np.exp(u)) * np.exp(-u / 2)
    B = {}
    for L, M in ((N // 4, 40), (N // 3, 40), (N // 2, 40), (N // 3, 80), (N // 3, 120)):
        g = pencil(y, L, M)
        B[f"L{L}_M{M}"] = [err(g, t) for t in Z[:5]]
    B1 = all(B[f"L{L}_M40"][3] > TOL for L in (N // 4, N // 2))
    B2 = any(all(e <= TOL for e in B[f"L{N // 3}_M{M}"]) for M in (80, 120))
    # Control
    C = {}
    for K in (20, 200):
        s = synth(K)
        C[K] = [err(pencil(s, N // 3, M), Z[3]) for M in (40, 120)]
    Cno = abs(C[20][1] - C[20][0]) < 0.005
    Ctail = C[200][1] < C[200][0]
    res["B"] = {"errors_g1_g5": B, "B1": bool(B1), "B2": bool(B2)}
    res["C"] = {"no_tail_M40_M120": C[20], "tail_M40_M120": C[200], "C_no_tail": bool(Cno), "C_tail": bool(Ctail)}
    res["M1"] = bool(A1); res["M2"] = bool(B1 and B2 and Cno and Ctail)
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k in ("B", "C", "M1", "M2")}, indent=1))
    print({k: v for k, v in res["A"].items() if k != "rows"})

if __name__ == "__main__":
    main()
