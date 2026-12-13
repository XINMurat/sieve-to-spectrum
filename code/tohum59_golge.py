"""KS-59: y = 1'deki gölge ξ'nin kaydırılmış ortalaması mı; bkz. audit/ks59-protocol-2026-12-13.md."""
import hashlib, json, platform, sys
from datetime import datetime, timezone
from pathlib import Path
import mpmath as mp
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks59-results" / "results.json"
PROT = ROOT / "audit" / "ks59-protocol-2026-12-13.md"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
H, PAD = 0.01, 4
BANDS = {"B1": (1, 29), "B2": (1001, 1100), "B3": (10001, 10100)}
ARMS = [("B1", 0.5), ("B1", 0.125), ("B1", 0.25), ("B1", 1.0), ("B2", 0.5), ("B3", 0.5)]
mp.mp.dps = 20

def F(a, tau):
    s = mp.mpc(0.5 + a, tau)
    th = mp.loggamma(s / 2).imag - tau / 2 * mp.log(mp.pi)
    return (mp.expj(th) * mp.zeta(s)).real

def zeros(a, lo, hi):
    n = int(round((hi - lo) / H)); ts = [lo + (hi - lo) * mp.mpf(j) / n for j in range(n + 1)]
    vs = [F(a, t) for t in ts]
    return np.array([float(mp.findroot(lambda t: F(a, t), (p, q), solver="illinois", tol=1e-14, maxsteps=200))
                     for p, q, vp, vq in zip(ts, ts[1:], vs, vs[1:]) if vp * vq < 0])

def stat(z, gam):
    d = []
    for g in gam:
        i = np.searchsorted(z, g)
        if 0 < i < len(z): d.append(min(g - z[i - 1], z[i] - g) / (z[i] - z[i - 1]))
    return {"n": len(d), "median": float(np.median(d)), "min": float(min(d)), "max": float(max(d)),
            "n_zeros_F": int(len(z)), "d": d}

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "mpmath": mp.__version__, "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__))}
    OUT.parent.mkdir(exist_ok=True)
    gam = {b: [float(mp.zetazero(k).imag) for k in range(n0, n1 + 1)] for b, (n0, n1) in BANDS.items()}
    rng = {b: ((2, 100) if b == "B1" else (int(g[0]) - PAD, int(g[-1]) + 1 + PAD)) for b, g in gam.items()}
    res["mean_gap"] = {b: (g[-1] - g[0]) / (len(g) - 1) for b, g in gam.items()}; res["range"] = rng
    S = {}
    for b, a in ARMS:
        S[f"{b},a={a}"] = stat(zeros(a, *rng[b]), gam[b])
        print(b, a, {k: v for k, v in S[f"{b},a={a}"].items() if k != "d"}, flush=True)
        if (b, a) == ("B1", 0.5):
            res["G"] = bool(abs(S["B1,a=0.5"]["median"] - 0.0589) <= 0.002 and S["B1,a=0.5"]["n"] == 28)
            if not res["G"]:
                res["stats"] = S; OUT.write_text(json.dumps(res, indent=1), encoding="utf-8"); sys.exit("gate failed")
    res["stats"] = S
    m = [S[f"B1,a={a}"]["median"] for a in (0.125, 0.25, 0.5, 1.0)]
    m1, m2, m3 = S["B1,a=0.5"]["median"], S["B2,a=0.5"]["median"], S["B3,a=0.5"]["median"]
    res["H1"] = bool(m[0] < m[1] < m[2] < m[3] and m[0] <= 0.025)
    res["H2"] = bool(m2 > m1 and m3 > m1)
    res["H3"] = bool(0.10 <= m2 <= 0.25 and 0.15 <= m3 <= 0.30)
    OUT.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print({k: res[k] for k in ("mean_gap", "G", "H1", "H2", "H3")})

if __name__ == "__main__":
    main()
