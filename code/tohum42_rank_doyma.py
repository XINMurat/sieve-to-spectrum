"""KS-42: sıfır katmanında rank doyması; bkz. audit/ks42-protocol-2026-12-13.md."""
import hashlib, json, platform
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks42-results" / "results.json"
PROT = ROOT / "audit" / "ks42-protocol-2026-12-13.md"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
XS = [10**5, 10**6, 10**7, 10**8]; XMAX = XS[-1]
DU = (np.log(1e7) - np.log(100)) / 2047; WMAX = 60.0
Z13 = [14.134725, 21.022040, 25.010858, 30.424876, 32.935062, 37.586178, 40.918719,
       43.327073, 48.005151, 49.773832, 52.970321, 56.446248, 59.347044]

def grid(X):
    n = int(np.floor((np.log(X) - np.log(100)) / DU)) + 1
    return np.log(100) + DU * np.arange(n)

def r99(y):
    y = y - y.mean(); N = len(y)
    F = np.fft.rfft(y); w = 2 * np.pi * np.fft.rfftfreq(N, DU); F[w > WMAX] = 0
    y = np.fft.irfft(F, N); L = N // 3
    H = np.lib.stride_tricks.sliding_window_view(y, L + 1)
    s = np.linalg.svd(H, compute_uv=False) ** 2
    return int(np.searchsorted(np.cumsum(s) / s.sum(), 0.99) + 1)

def hrank(seq):
    H = np.array([seq[i:i + 20] for i in range(len(seq) - 19)], dtype=float)
    s = np.linalg.svd(H / np.abs(H).max(), compute_uv=False)
    return int((s > 1e-9 * s[0]).sum())

def sieve(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for p in range(2, int(n ** 0.5) + 1):
        if s[p]: s[p * p::p] = False
    return np.nonzero(s)[0]

def theta_at(pr, x):
    c = np.concatenate([[0.0], np.cumsum(np.log(pr.astype(float)))])
    return c[np.searchsorted(pr, x, side="right")]

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "numpy": np.__version__, "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__))}
    # G1
    q = 2; E1 = [complex(-1, 1)]; E2 = [complex(0, 2 ** 0.5)]
    def Nm(roots):
        return [q ** m + 1 - sum(2 * (a ** m).real for a in roots) for m in range(1, 41)]
    g1 = {"E1": hrank(Nm(E1)), "E2": hrank(Nm(E2)), "g2_synth": hrank(Nm(E1 + E2))}
    res["G1"] = {"ranks": g1, "passed": g1 == {"E1": 4, "E2": 4, "g2_synth": 6}}
    # G2
    rng = np.random.default_rng(0); g2 = {}
    for X in XS:
        u = grid(X)
        y = sum(-2 * np.real(np.exp(1j * g * u) / (0.5 + 1j * g)) for g in Z13) + rng.normal(0, 0.02, len(u))
        g2[X] = r99(y)
    res["G2"] = {"r99": g2, "ratio": g2[XMAX] / g2[XS[0]], "passed": g2[XMAX] / g2[XS[0]] <= 1.25}
    # real
    pr = sieve(XMAX); real = {}
    for X in XS:
        u = grid(X); x = np.floor(np.exp(u))
        psi = sum(theta_at(pr, np.floor(x ** (1 / k) + 1e-9)) for k in range(1, 28))
        real[X] = r99((psi - np.exp(u)) * np.exp(-u / 2))
    res["real"] = {"r99": real, "ratio": real[XMAX] / real[XS[0]]}
    res["P1"] = bool(real[XMAX] / real[XS[0]] <= 1.25)
    del pr
    # Cramér
    ratios = []; cr = []
    for seed in range(20):
        g = np.random.default_rng(1000 + seed); pc = []
        for a in range(3, XMAX + 1, 10**7):
            n = np.arange(a, min(a + 10**7, XMAX + 1))
            pc.append(n[g.random(len(n)) < 1 / np.log(n)])
        pc = np.concatenate(pc); r = {}
        for X in XS:
            u = grid(X)
            r[X] = r99((theta_at(pc, np.floor(np.exp(u))) - np.exp(u)) * np.exp(-u / 2))
        cr.append(r); ratios.append(r[XMAX] / r[XS[0]])
    res["cramer"] = {"r99": cr, "ratios": ratios, "median_ratio": float(np.median(ratios))}
    res["P2"] = bool(np.median(ratios) >= 1.5)
    res["H1"] = bool(res["G1"]["passed"] and res["G2"]["passed"] and res["P1"] and res["P2"])
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(res, indent=1, default=str), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("G1", "G2", "real", "P1", "P2", "H1")}, indent=1, default=str))
    print("cramer median", res["cramer"]["median_ratio"], "first", cr[0])

if __name__ == "__main__":
    main()
