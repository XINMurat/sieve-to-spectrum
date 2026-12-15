"""KS-75: why the block bound of KS-74 is reached exactly: free directions against constraints.

Protocol: audit/ks75-protocol-2026-12-15.md. Instrument: tohum55_weil_formu, unchanged.
Run: python code/tohum75_sinir.py   ->   audit/ks75-results/results.json
"""
import json
from math import cos, exp, log, pi
from pathlib import Path

import numpy as np
import scipy.linalg as sl

from tohum55_weil_formu import LMAX, OMEGA, XMAX, atoms, form, freqs, lowner, weights

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks75-results"
L = LMAX
ELLS = (0.05, 0.1, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.7, 2.0, 2.5, 3.0, 4.0)
REACH, NEAR = 1e-6, 1e-6


def main():
    nu, w, T = freqs(L)
    M = L * T @ T.T
    sv = np.ones(XMAX + 1, bool); sv[:2] = False
    for i in range(2, int(XMAX ** 0.5) + 1):
        if sv[i]:
            sv[i * i::i] = False
    G = T @ form(L, weights(np.flatnonzero(sv))) @ T.T
    mass = lambda u, c: T @ lowner(nu, w, *atoms(w, L, np.array([u]), np.array([c]))) @ T.T
    lam0 = float(sl.eigh(G, M, eigvals_only=True)[0])
    k55 = json.loads((ROOT / "audit/ks55-results/results.json").read_text(encoding="utf-8"))
    k74 = json.loads((ROOT / "audit/ks74-results/results.json").read_text(encoding="utf-8"))
    g102 = float(sl.eigh(G - mass(log(102), log(102) / 102 ** 0.5), M, eigvals_only=True)[0])
    s102 = next(r["lam_min"] for r in k74["rows"] if r["arm"] == "F" and r["x"] == 102)
    gates = {"G1": bool(abs(g102 - s102) < 1e-9), "G2": bool(abs(lam0 - k55["A"]["lam_min"][-1]) < 1e-9)}
    rows = []
    for arm, m in (("S3", 3), ("S2", 2)):
        c = 2 * cos(pi / (m + 1))
        for ell in ELLS:
            u = (L - ell) / (m - 1)
            assert int(L / u + 1e-12) + 1 == m
            wt = u * exp(-u / 2)
            P = mass(u, wt)
            lam, vec = sl.eigh(G - P, M)
            v = vec[:, 0]
            r = -lam[0] / (c * wt)
            r0 = float(sl.eigh(P, M, eigvals_only=True)[-1]) / (c * wt)
            rows.append({"arm": arm, "m": m, "ell": ell, "u": u, "w": wt, "lam_min": float(lam[0]), "r": float(r), "r0": float(r0),
                         "d": int((lam - lam[0] < NEAR).sum()), "energy_true_form": float(v @ G @ v), "free_estimate": OMEGA / pi * ell})
            print(f"{arm} l={ell:<5} u={u:.4f}  1-r {1 - r:.3e}  1-r0 {1 - r0:.3e}  d {rows[-1]['d']:>3}  energy {rows[-1]['energy_true_form']:.2e}",
                  flush=True)
    get = lambda a, e: next(x for x in rows if x["arm"] == a and x["ell"] == e)

    def crossing(a):
        ok = [1 - get(a, e)["r"] < REACH for e in ELLS]
        for i in range(len(ELLS)):
            if all(ok[i:]):
                return ELLS[i]
        return None

    c3, c2 = crossing("S3"), crossing("S2")
    idx = lambda e: ELLS.index(e) if e in ELLS else None
    reached = [x for x in rows if 1 - x["r"] < REACH]
    preds = {"P1": bool(all(1 - x["r0"] < REACH for x in rows if x["ell"] >= 0.6) and all(1 - get(a, 0.05)["r0"] > 1e-3 for a in ("S3", "S2"))),
             "P2": bool(all(1 - x["r"] > 1e-3 for x in rows if x["ell"] <= 0.6)),
             "P3": bool(all(1 - x["r"] < 1e-8 for x in rows if x["ell"] >= 2.5)),
             "P4": bool(c3 in (1.0, 1.2, 1.4, 1.7)),
             "P5": bool(c3 is not None and c2 is not None and abs(idx(c3) - idx(c2)) <= 1),
             "P6": bool(all(abs(get("S3", e)["d"] - (OMEGA / pi * e - 19)) <= 8 for e in (2.5, 3.0, 4.0))),
             "P7": bool(len(reached) > 0 and all(x["energy_true_form"] < 1e-8 for x in reached))}
    res = {"L": L, "omega": OMEGA, "dim": int(G.shape[0]), "lam_unmoved": lam0, "gate_102": g102, "crossing_S3": c3, "crossing_S2": c2,
           "rows": rows, "gates": gates, "predictions": preds}
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"crossing_S3": c3, "crossing_S2": c2, "gates": gates, "predictions": preds}))


if __name__ == "__main__":
    main()
