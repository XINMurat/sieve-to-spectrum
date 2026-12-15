"""KS-88: the step at which a lattice becomes visible to the form, at two bands.

Protocol: audit/ks88-protocol-2026-12-15.md. Instrument: tohum55_weil_formu; only its band constant is set.
Run: python code/tohum88_gecis.py   ->   audit/ks88-results/results.json
"""
import json
from pathlib import Path

import numpy as np
import scipy.linalg as sl

import tohum55_weil_formu as t55
from tohum87_kafes import PMAX, SEEDS, masses

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks88-results"
BANDS = (40.0, 20.0)
HS = (0.02, 0.03, 0.04, 0.05, 0.06, 0.08, 0.1, 0.13, 0.16, 0.2, 0.25)
L = t55.LMAX


def main():
    sv = np.ones(PMAX + 1, bool); sv[:2] = False
    for i in range(2, int(PMAX ** 0.5) + 1):
        if sv[i]:
            sv[i * i::i] = False
    u = np.log(np.flatnonzero(sv).astype(float))
    k55 = json.loads((ROOT / "audit/ks55-results/results.json").read_text(encoding="utf-8"))
    k87 = {x["h"]: x for x in json.loads((ROOT / "audit/ks87-results/results.json").read_text(encoding="utf-8"))["A_B"]}
    res = {"bands": {}}; g2 = True
    for band in BANDS:
        t55.OMEGA = band
        nu, w, T = t55.freqs(L); ip, dp = t55.pole(w, L); ia, da = t55.arch(w, L); M = L * T @ T.T

        def lam(v):
            im, dm = t55.atoms(w, L, *masses(v))
            return float(sl.eigh(T @ t55.lowner(nu, w, ip + ia - im, dp + da - dm) @ T.T, M, eigvals_only=True)[0])

        base = lam(u); rows = []
        for h in HS:
            s0 = lam(h * np.round(u / h)); s1 = lam(h * (np.round(u / h - 0.5) + 0.5))
            jit = [lam(u + np.random.default_rng(sd).uniform(-h / 2, h / 2, len(u))) for sd in SEEDS]
            med = float(np.median(jit))
            rows.append({"h": h, "snapped": s0, "snapped_shifted": s1, "jitter": jit, "jitter_median": med, "R": s0 / med, "R_shifted": s1 / med})
            print(band, rows[-1], flush=True)
            if band == 40.0 and h in k87:
                g2 &= abs(s0 - k87[h]["snapped"]) < 1e-9 and max(abs(a - b) for a, b in zip(jit, k87[h]["jitter"])) < 1e-9
        hs = [x["h"] for x in rows if x["R"] < 0.6]
        res["bands"][str(band)] = {"dimension": int(T.shape[0]), "base_lam_min": base, "rows": rows, "h_star": min(hs) if hs else None}
    b40, b20 = res["bands"]["40.0"], res["bands"]["20.0"]
    r40 = {x["h"]: x for x in b40["rows"]}
    gates = {"G1": bool(abs(b40["base_lam_min"] - k55["A"]["lam_min"][-1]) < 1e-9), "G2": bool(g2), "G3": bool(b20["base_lam_min"] >= -1e-6)}
    preds = {"P1": b40["h_star"] in (0.06, 0.08, 0.1), "P2": b20["h_star"] in (0.13, 0.16, 0.2),
             "P3": bool(b40["h_star"] is not None and b20["h_star"] is not None and b20["h_star"] > b40["h_star"]),
             "P4": bool(all(r40[h]["R_shifted"] < 0.6 for h in (0.13, 0.16, 0.2, 0.25))),
             "P5": bool(all(0.5 <= x["R"] <= 2 for b in (b40, b20) for x in b["rows"] if x["h"] <= 0.04))}
    res.update({"gates": gates, "predictions": preds})
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"h_star": {b: res["bands"][b]["h_star"] for b in res["bands"]}, "gates": gates, "predictions": preds}))


if __name__ == "__main__":
    main()
