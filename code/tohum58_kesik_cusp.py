"""KS-58: kesik cusp'ın doğruya koyduğu sıfırlar; bkz. audit/ks58-protocol-2026-12-13.md."""
import hashlib, json, platform
from datetime import datetime, timezone
from pathlib import Path
import mpmath as mp
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks58-results" / "results.json"
PROT = ROOT / "audit" / "ks58-protocol-2026-12-13.md"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
YS, T0, T1, HLINE, HBOX, GMAX = (1, 2, 5), 1, 50, 0.005, 0.02, 100
mp.mp.dps = 25
xi = lambda s: mp.pi ** (-s / 2) * mp.gamma(s / 2) * mp.zeta(s)
a0 = lambda y, s: xi(2 * s) * mp.mpf(y) ** s + xi(2 * s - 1) * mp.mpf(y) ** (1 - s)
X = lambda t: xi(mp.mpc(1, 2 * t)) * mp.exp(mp.pi * t / 2)          # ölçekli; işaret değişmez
f = lambda y, t: (X(t) * mp.expj(t * mp.log(y))).real

def line_zeros(y, ts, xs):
    vs = [(x * mp.expj(t * mp.log(y))).real for t, x in zip(ts, xs)]
    return [mp.findroot(lambda t: f(y, t), (a, b), solver="illinois", tol=1e-18, maxsteps=200)
            for a, b, va, vb in zip(ts, ts[1:], vs, vs[1:]) if va * vb < 0]

def winding(y):
    seg = lambda a, b, h: [a + (b - a) * mp.mpf(j) / n for n in [int(mp.ceil(abs(b - a) / h))] for j in range(n)]
    c = [mp.mpc(-2, T0), mp.mpc(3, T0), mp.mpc(3, T1), mp.mpc(-2, T1)]
    pts = sum((seg(c[i], c[(i + 1) % 4], HBOX) for i in range(4)), [])
    v = [a0(y, s) for s in pts]; v.append(v[0])
    tot = mp.fsum(mp.arg(b / a) for a, b in zip(v, v[1:]))
    return float(tot / (2 * mp.pi)), float(max(abs(mp.arg(b / a)) for a, b in zip(v, v[1:])))

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "mpmath": mp.__version__, "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__))}
    OUT.parent.mkdir(exist_ok=True)
    n = int(round((T1 - T0) / HLINE))
    ts = [T0 + (T1 - T0) * mp.mpf(j) / n for j in range(n + 1)]; xs = [X(t) for t in ts]
    Z = {y: line_zeros(y, ts, xs) for y in YS}
    res["N_line"] = {str(y): len(Z[y]) for y in YS}
    res["zeros"] = {str(y): [float(z) for z in Z[y]] for y in YS}
    print(res["N_line"], flush=True)
    W = {y: winding(y) for y in YS}
    res["winding"] = {str(y): W[y][0] for y in YS}; res["max_step_arg"] = {str(y): W[y][1] for y in YS}
    res["P1"] = bool(all(abs(W[y][0] - len(Z[y])) < 0.01 for y in YS))
    d2, d5 = len(Z[2]) - len(Z[1]), len(Z[5]) - len(Z[1])
    res["P2_diffs"] = [d2, d5]; res["P2"] = bool(d2 in (10, 11, 12) and d5 in (24, 25, 26, 27))
    dt = []
    for z in Z[1]:
        fy = (X(z) * mp.mpc(0, z) * mp.expj(0)).real      # y = 1: d/dy Re[X y^{it}] = Re[X i t]
        ft = mp.diff(lambda t: f(1, t), z)
        dt.append(float(-fy / ft))
    res["dt_dy_at_y1"] = dt
    res["P3"] = bool(all(d < 0 for z, d in zip(Z[1], dt) if z >= 5))
    half = [mp.zetazero(k).imag / 2 for k in range(1, 30)]
    assert 2 * half[-1] <= GMAX < float(mp.zetazero(30).imag)
    P4 = {}
    for y in YS:
        z = np.array([float(v) for v in Z[y]]); d = []
        for g in map(float, half):
            i = np.searchsorted(z, g)
            if 0 < i < len(z): d.append(min(g - z[i - 1], z[i] - g) / (z[i] - z[i - 1]))
        P4[str(y)] = {"n": len(d), "median": float(np.median(d)), "min": float(min(d)), "d": d}
    res["P4_stats"] = P4
    res["P4"] = bool(all(0.10 <= v["median"] <= 0.40 and v["min"] >= 0.001 for v in P4.values()))
    OUT.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print(json.dumps({k: v for k, v in res.items() if k not in ("zeros", "P4_stats", "dt_dy_at_y1")}, indent=1))
    print({y: (v["n"], round(v["median"], 4), round(v["min"], 4)) for y, v in P4.items()})
    print("dt/dy (t<5):", [(round(float(z), 3), round(d, 4)) for z, d in zip(Z[1], dt) if z < 5])

if __name__ == "__main__":
    main()
