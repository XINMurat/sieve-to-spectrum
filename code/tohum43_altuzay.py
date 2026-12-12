"""KS-43: sıfır katmanında alt uzay kararlılığı; bkz. audit/ks43-protocol-2026-12-13.md."""
import hashlib, json, platform, sys
from datetime import datetime, timezone
from pathlib import Path
import numpy as np, sympy
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum42_rank_doyma import grid, sieve, theta_at, Z13, XS, XMAX, DU, WMAX  # noqa: E402
OUT = ROOT / "audit" / "ks43-results" / "results.json"
PROT = ROOT / "audit" / "ks43-protocol-2026-12-13.md"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
L0 = 683; K = 26

def sub(y):
    y = y - y.mean(); N = len(y)
    F = np.fft.rfft(y); w = 2 * np.pi * np.fft.rfftfreq(N, DU); F[w > WMAX] = 0
    y = np.fft.irfft(F, N)
    H = np.lib.stride_tricks.sliding_window_view(y, L0 + 1)
    _, _, Vt = np.linalg.svd(H, full_matrices=False)
    return Vt[:K].T

def dist(A, B):
    return float(np.linalg.norm(A @ A.T - B @ B.T) ** 2 / (2 * K))

def ds(sig):
    S = {X: sub(sig(X)) for X in XS}
    return {X: dist(S[X], S[XMAX]) for X in XS[:-1]}

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "numpy": np.__version__, "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__))}
    def Nm(roots):
        return [sympy.nsimplify(2 ** m + 1 - sum(2 * sympy.re(sympy.expand(a ** m)) for a in roots)) for m in range(1, 41)]
    E1 = [-1 + sympy.I]; E2 = [sympy.sqrt(2) * sympy.I]
    rk = {n: sympy.Matrix([[s[i + j] for j in range(20)] for i in range(21)]).rank()
          for n, s in (("E1", Nm(E1)), ("E2", Nm(E2)), ("g2", Nm(E1 + E2)))}
    res["G1"] = {"ranks": rk, "passed": rk == {"E1": 4, "E2": 4, "g2": 6}}
    rng = np.random.default_rng(0); noise = rng.normal(0, 0.02, len(grid(XMAX)))
    def syn(X):
        u = grid(X)
        return sum(-2 * np.real(np.exp(1j * g * u) / (0.5 + 1j * g)) for g in Z13) + noise[:len(u)]
    pr = sieve(XMAX)
    def real(X):
        u = grid(X); x = np.floor(np.exp(u))
        psi = sum(theta_at(pr, np.floor(x ** (1 / k) + 1e-9)) for k in range(1, 28))
        return (psi - np.exp(u)) * np.exp(-u / 2)
    dsyn, dreal = ds(syn), ds(real)
    del pr
    dcr = []
    for seed in range(20):
        g = np.random.default_rng(1000 + seed); pc = []
        for a in range(3, XMAX + 1, 10**7):
            n = np.arange(a, min(a + 10**7, XMAX + 1)); pc.append(n[g.random(len(n)) < 1 / np.log(n)])
        pc = np.concatenate(pc)
        dcr.append(ds(lambda X: (theta_at(pc, np.floor(np.exp(grid(X)))) - np.exp(grid(X))) * np.exp(-grid(X) / 2)))
    c5 = [d[XS[0]] for d in dcr]; c6 = [d[XS[1]] for d in dcr]
    res.update({"synthetic": dsyn, "real": dreal, "cramer": dcr,
                "G2": {"passed": bool(dsyn[XS[0]] < min(c5))},
                "P1": bool(dreal[XS[0]] < min(c5)), "P2": bool(dreal[XS[1]] < min(c6)),
                "cramer_1e5_range": [min(c5), float(np.median(c5)), max(c5)],
                "cramer_1e6_range": [min(c6), float(np.median(c6)), max(c6)]})
    res["H1"] = bool(res["G1"]["passed"] and res["G2"]["passed"] and res["P1"] and res["P2"])
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("G1", "G2", "synthetic", "real", "P1", "P2", "cramer_1e5_range", "cramer_1e6_range", "H1")}, indent=1, default=str))

if __name__ == "__main__":
    main()
