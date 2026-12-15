"""KS-84: the Nyman-Beurling distance at small N.

Protocol: audit/ks84-protocol-2026-12-15.md.
Run: python code/tohum84_nyman.py   ->   audit/ks84-results/results.json
"""
import json
from math import atan, log, pi
from pathlib import Path

import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks84-results"
T, H = 1000.0, 0.05
NS = (10, 20, 50, 100, 200)
GAMMA1 = 14.134725141734693


def mobius(n):
    m = np.ones(n + 1, int); isp = np.ones(n + 1, bool)
    for p in range(2, n + 1):
        if isp[p]:
            isp[2 * p::p] = False; m[p::p] *= -1; m[p * p::p * p] = 0
    return m


def main():
    mp.mp.dps = 15
    t = np.arange(H / 2, T, H)                      # midpoints, t > 0; the integrand is even in t
    z = np.array([complex(mp.zeta(mp.mpc(0.5, float(x)))) for x in t])
    wt = 2 * H / (2 * pi) / (0.25 + t * t)           # factor 2 for t < 0
    g1 = float(wt.sum())
    k = np.arange(1, max(NS) + 1)
    B = z[:, None] * np.exp(-(0.5 + 1j * t[:, None]) * np.log(k)[None, :])
    sw = np.sqrt(wt)
    Afull = np.vstack([(B.real) * sw[:, None], (B.imag) * sw[:, None]])
    rhs = np.concatenate([sw, np.zeros(len(t))])
    mu = mobius(max(NS)); rows, coef = [], {}
    for N in NS:
        c = np.linalg.lstsq(Afull[:, :N], rhs, rcond=None)[0]
        num = np.abs(1 - B[:, :N] @ c) ** 2
        d2 = float((wt * num).sum())
        rows.append({"N": N, "d2": d2, "d2_logN": d2 * log(N), "share_below_t50": float((wt * num)[t < 50].sum() / d2)})
        coef[N] = c
        print(rows[-1], flush=True)
    c100 = coef[100]; m100 = mu[1:101]
    corr = float(np.corrcoef(c100, m100)[0, 1])
    sf, rp = np.abs(c100[m100 != 0]).mean(), np.abs(c100[m100 == 0]).mean()
    z1 = complex(mp.zeta(mp.mpc(0.5, GAMMA1)))
    num1 = float(abs(1 - z1 * (np.exp(-(0.5 + 1j * GAMMA1) * np.log(k)) @ coef[200])) ** 2)
    d = {r["N"]: r["d2"] for r in rows}
    gates = {"G1": bool(abs(g1 - 2 / pi * atan(2 * T)) < 1e-4), "G2": bool(all(d[a] >= d[b] - 1e-12 for a, b in zip(NS[:-1], NS[1:]))),
             "G3": bool(abs(num1 - 1) < 1e-6)}
    preds = {"P1": bool(0.03 <= d[100] * log(100) <= 0.15), "P2": bool(corr >= 0.8), "P3": bool(rp < 0.3 * sf), "P4": bool(d[200] > 0.5 * d[20])}
    res = {"T": T, "step": H, "quadrature_c0": g1, "rows": rows, "corr_c100_mobius": corr, "mean_abs_c_squarefree": float(sf),
           "mean_abs_c_repeated": float(rp), "numerator_at_first_zero": num1, "c100": c100.tolist(), "c20": coef[20].tolist(),
           "profile_N200": {"t": t[::20][:400].tolist(), "numerator": (np.abs(1 - B @ coef[200]) ** 2)[::20][:400].tolist()},
           "gates": gates, "predictions": preds}
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({k2: res[k2] for k2 in ("quadrature_c0", "corr_c100_mobius", "mean_abs_c_squarefree", "mean_abs_c_repeated",
                                             "numerator_at_first_zero", "gates", "predictions")}))
    print("c20", np.round(coef[20], 3).tolist())


if __name__ == "__main__":
    main()
