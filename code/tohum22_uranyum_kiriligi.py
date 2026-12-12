"""KS-22: uranyum analojisinin kırıldığı yer; bkz. audit/ks22-protocol-2026-12-12.md."""
import hashlib
import json
import platform
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
from scipy import integrate

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks22-results" / "results.json"
PROTOCOL = ROOT / "audit" / "ks22-protocol-2026-12-12.md"
ZEROS = ROOT / "audit" / "ks17-results" / "zeros.npy"
EG = 0.5772156649015329


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def nbar(g):
    return g / (2 * np.pi) * np.log(g / (2 * np.pi * np.e)) + 7 / 8


def sigma2_gue(L):
    f = lambda r: (L - r) * (np.sinc(r)) ** 2  # np.sinc(r) = sin(pi r)/(pi r)
    return L - 2 * integrate.quad(f, 0, L, limit=500)[0]


def sigma2_emp(x, L, rng, k=20000):
    s = rng.uniform(x[0], x[-1] - L, k)
    c = np.searchsorted(x, s + L) - np.searchsorted(x, s)
    return float(np.var(c))


def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(), "numpy": np.__version__,
           "protocol_sha256": sha(PROTOCOL), "script_sha256": sha(Path(__file__)), "zeros_sha256": sha(ZEROS)}
    z = np.sort(np.load(ZEROS))
    z = z[(z >= 1e4) & (z <= 2e4)]
    x = nbar(z)
    rng0 = np.random.default_rng(0)
    pois = np.sort(rng0.uniform(x[0], x[-1], len(x)))
    g1v = sigma2_emp(pois, 10, np.random.default_rng(1))
    g2v = (sigma2_gue(50), (np.log(2 * np.pi * 50) + EG + 1) / np.pi**2)
    res["gate"] = {"G1_poisson_S2_10": g1v, "G2": g2v, "passed": bool(9 <= g1v <= 11 and abs(g2v[0] / g2v[1] - 1) < 0.02)}
    if not res["gate"]["passed"]:
        OUT.parent.mkdir(parents=True, exist_ok=True); OUT.write_text(json.dumps(res, indent=2)); print(res); return
    s = np.diff(x); s = np.sort(s / s.mean())
    emp = np.arange(1, len(s) + 1) / len(s)
    tt = np.linspace(0, 6, 60001)
    pg = 32 / np.pi**2 * tt**2 * np.exp(-4 * tt**2 / np.pi)
    Cg = np.concatenate([[0], np.cumsum((pg[1:] + pg[:-1]) / 2 * np.diff(tt))])
    cdf_goe = 1 - np.exp(-np.pi * s**2 / 4)
    cg = np.interp(s, tt, Cg)
    D_gue = float(np.max(np.abs(emp - cg)))
    D_goe = float(np.max(np.abs(emp - cdf_goe)))
    rng = np.random.default_rng(1)
    Ls = np.round(np.concatenate([np.arange(0.5, 3.01, 0.25), np.arange(4, 25, 1.0), np.arange(25, 50.01, 1.0)]), 3)
    rows = []
    for L in Ls:
        e, g = sigma2_emp(x, L, rng), sigma2_gue(L)
        rows.append({"L": float(L), "S2_zeta": e, "S2_gue": g, "ratio": e / g})
    r = np.array([row["ratio"] for row in rows])
    short = float(r[(Ls >= 0.5) & (Ls <= 3)].mean())
    long_ = float(r[(Ls >= 25) & (Ls <= 50)].mean())
    first95 = next((row["L"] for row in rows if row["ratio"] < 0.95), None)
    T = 1.5e4
    res.update({
        "n_zeros": int(len(z)), "L_max_berry": float(np.log(T / (2 * np.pi)) / np.log(2)),
        "D_gue": D_gue, "D_goe": D_goe,
        "P1": {"passed": D_gue < D_goe / 2},
        "P2": {"mean_ratio_0.5_3": short, "passed": 0.9 <= short <= 1.1},
        "P3": {"mean_ratio_25_50": long_, "passed": long_ <= 0.9},
        "descriptive": {"first_L_ratio_below_0.95": first95, "curve": rows},
    })
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("gate", "n_zeros", "L_max_berry", "D_gue", "D_goe", "P1", "P2", "P3")}, indent=1))
    print("first L below 0.95:", first95)
    for row in rows[::4]:
        print(row["L"], round(row["S2_zeta"], 3), round(row["S2_gue"], 3), round(row["ratio"], 3))


if __name__ == "__main__":
    main()
