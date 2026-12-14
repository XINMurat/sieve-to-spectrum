"""KS-74: why 101 cost 2.82 times its weight in KS-73: powers or blocks.

Protocol: audit/ks74-protocol-2026-12-14.md. Instrument: tohum55_weil_formu, unchanged.
Run: python code/tohum74_blok.py   ->   audit/ks74-results/results.json
"""
import json
from math import cos, floor, log, pi
from pathlib import Path

import numpy as np

from tohum55_weil_formu import LMAX, XMAX, atoms, eig, form, freqs, lowner, weights

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks74-results"
L = LMAX
FALSE = (2002, 502, 202, 102, 62, 38, 22, 18, 12)
DELETE = (2003, 499, 211, 101, 53, 37)
MOVE = (2003, 211, 53)
DU = 0.1


def mass(u, c):
    """Form contribution of removing a point mass c at u (adding one is the negative)."""
    nu, w, _ = freqs(L)
    return lowner(nu, w, *atoms(w, L, np.array([u]), np.array([c])))


def blocks(u):
    return floor(L / u + 1e-12) + 1


def bound(m):
    return 2 * cos(pi / (m + 1))


def main():
    sv = np.ones(XMAX + 1, bool); sv[:2] = False
    for i in range(2, int(XMAX ** 0.5) + 1):
        if sv[i]:
            sv[i * i::i] = False
    assert not any(sv[x] for x in FALSE) and all(sv[p] for p in DELETE + MOVE)
    G = form(L, weights(np.flatnonzero(sv)))
    lam0 = float(eig(L, G)[0])
    wt = lambda x: log(x) / x ** 0.5
    k55 = json.loads((ROOT / "audit/ks55-results/results.json").read_text(encoding="utf-8"))
    k73 = json.loads((ROOT / "audit/ks73-results/results.json").read_text(encoding="utf-8"))
    g_false = float(eig(L, G - mass(log(10008), wt(10007)))[0])
    g_move = float(eig(L, G + mass(log(101), wt(101)) - mass(log(101) + DU, wt(101)))[0])
    s_move = next(r["lam_min"] for r in k73["rows"] if r["p"] == 101 and r["move"] == "0.1")
    gates = {"G1": bool(abs(g_false - k73["lam_false_prime_10008"]) < 1e-9 and abs(g_move - s_move) < 1e-6),
             "G2": bool(abs(lam0 - k55["A"]["lam_min"][-1]) < 1e-9)}
    rows = []

    def add(arm, x, lam, factor=1):
        m, w = blocks(log(x)), wt(x)
        cost = -lam / w
        rows.append({"arm": arm, "x": x, "m": m, "w": w, "lam_min": lam, "cost_in_w": cost, "bound": factor * bound(m),
                     "ratio_to_bound": cost / (factor * bound(m))})
        print(f"{arm} x={x:<5} m={m}  lam_min {lam:+.6f}  cost/w {cost:.4f}  bound {factor * bound(m):.4f}  ratio {rows[-1]['ratio_to_bound']:.4f}",
              flush=True)

    for x in FALSE:
        add("F", x, float(eig(L, G - mass(log(x), wt(x)))[0]))
    for p in DELETE:
        add("D", p, float(eig(L, G + mass(log(p), wt(p)))[0]))
    for p in MOVE:
        add("M", p, float(eig(L, G + mass(log(p), wt(p)) - mass(log(p) + DU, wt(p)))[0]), factor=2)
    arm = lambda a: [r for r in rows if r["arm"] == a]
    f102 = next(r for r in rows if r["arm"] == "F" and r["x"] == 102)
    near = lambda rs, tol: bool(all(abs(r["ratio_to_bound"] - 1) <= tol for r in rs))
    preds = {"P1": bool(f102["cost_in_w"] > 1.3),
             "P2": bool(all(r["ratio_to_bound"] <= 1.005 for r in arm("F") + arm("D"))),
             "P3": near([r for r in arm("F") if r["m"] in (2, 3, 4)], 0.03),
             "P4": near([r for r in arm("F") if r["m"] in (5, 6)], 0.03),
             "P5": near(arm("D"), 0.03), "P6": near(arm("M"), 0.04)}
    res = {"L": L, "lam_unmoved": lam0, "gate_false_10008": g_false, "gate_move_101": g_move, "rows": rows, "gates": gates,
           "predictions": preds}
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"gates": gates, "predictions": preds}))


if __name__ == "__main__":
    main()
