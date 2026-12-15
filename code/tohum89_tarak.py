"""KS-89: where the jump falls at band 20, and the lattice's own pole.

Protocol: audit/ks89-protocol-2026-12-15.md. Instrument: tohum55_weil_formu; only its band constant is set.
Run: python code/tohum89_tarak.py   ->   audit/ks89-results/results.json
"""
import json
from math import sinh
from pathlib import Path

import numpy as np
import scipy.linalg as sl

import tohum55_weil_formu as t55
from tohum87_kafes import PMAX, SEEDS, masses

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks89-results"
L = t55.LMAX
A_STEPS = {20.0: (0.25, 0.28, 0.30, 0.32, 0.34, 0.36, 0.40), 40.0: (0.14, 0.15, 0.155)}
B_STEPS = (0.05, 0.1, 0.13, 0.16, 0.2, 0.25)


def piece(w, a, sg):
    """The density e^(sg u) du on (0, a], as (im, dg) in the instrument's convention."""
    A = sg + 1j * w
    s = (np.exp(A * a) - 1) / A; s1 = (np.exp(A * a) * (A * a - 1) + 1) / A ** 2
    return s.imag, 2 * (L * s - s1).real


def snap(u, h, off):
    return h * (np.round(u / h - off) + off)


def comb(w, h, off):
    """Lattice pole: mass 2 sinh(h/2) e^(x/2) on each lattice point x in (0, L]; the density kept below the first cell; e^(-u/2) kept."""
    n0 = 1 if off == 0 else 0
    x = h * (np.arange(n0, int(L / h) + 2) + off); x = x[x <= L + 1e-12]
    im, dg = t55.atoms(w, L, x, 2 * sinh(h / 2) * np.exp(x / 2))
    if off == 0:
        i1, d1 = piece(w, h / 2, 0.5); im, dg = im + i1, dg + d1
    i2, d2 = piece(w, L, -0.5)
    return im + i2, dg + d2


def main():
    sv = np.ones(PMAX + 1, bool); sv[:2] = False
    for i in range(2, int(PMAX ** 0.5) + 1):
        if sv[i]:
            sv[i * i::i] = False
    u = np.log(np.flatnonzero(sv).astype(float))
    k55 = json.loads((ROOT / "audit/ks55-results/results.json").read_text(encoding="utf-8"))
    k88 = json.loads((ROOT / "audit/ks88-results/results.json").read_text(encoding="utf-8"))["bands"]
    old = lambda b, h: next(x for x in k88[b]["rows"] if x["h"] == h)
    res, g = {"A": {}, "B": [], "C": {}}, {}
    for band in (20.0, 40.0):
        t55.OMEGA = band
        nu, w, T = t55.freqs(L); ip, dp = t55.pole(w, L); ia, da = t55.arch(w, L); M = L * T @ T.T

        def lam(v, pole=None):
            pi_, pd_ = (ip, dp) if pole is None else pole
            im, dm = t55.atoms(w, L, *masses(v))
            return float(sl.eigh(T @ t55.lowner(nu, w, pi_ + ia - im, pd_ + da - dm) @ T.T, M, eigvals_only=True)[0])

        rows = []
        for h in A_STEPS[band]:
            jit = [lam(u + np.random.default_rng(sd).uniform(-h / 2, h / 2, len(u))) for sd in SEEDS]; med = float(np.median(jit))
            row = {"h": h, "snapped": lam(snap(u, h, 0)), "jitter": jit, "jitter_median": med}
            if band == 20.0:
                row["snapped_shifted"] = lam(snap(u, h, 0.5)); row["R_shifted"] = row["snapped_shifted"] / med
            row["R"] = row["snapped"] / med; rows.append(row); print(band, row, flush=True)
        res["A"][str(band)] = rows
        if band == 20.0:
            g["G2b"] = abs(rows[0]["snapped"] - old("20.0", 0.25)["snapped"]) < 1e-9
        else:
            a, b = piece(w, L, 0.5); c, d = piece(w, L, -0.5)
            g["G3"] = float(max(np.abs(a + c - ip).max() / np.abs(ip).max(), np.abs(b + d - dp).max() / np.abs(dp).max())) < 1e-10
            g["G1"] = abs(lam(u) - k55["A"]["lam_min"][-1]) < 1e-9
            for h in B_STEPS:
                row = {"h": h, "snapped_integer_pole": lam(snap(u, h, 0)), "snapped_comb_pole": lam(snap(u, h, 0), comb(w, h, 0)),
                       "jitter_median_ks88": old("40.0", h)["jitter_median"] if h != 0.05 else old("40.0", 0.05)["jitter_median"]}
                if h >= 0.16:
                    row["shifted_comb_pole"] = lam(snap(u, h, 0.5), comb(w, h, 0.5)); row["shifted_integer_pole_ks88"] = old("40.0", h)["snapped_shifted"]
                res["B"].append(row); print("B", row, flush=True)
            g["G2a"] = abs(next(x for x in res["B"] if x["h"] == 0.2)["snapped_integer_pole"] - old("40.0", 0.2)["snapped"]) < 1e-9
            res["C"] = {"h": 0.2, "true_primes_comb_pole": lam(u, comb(w, 0.2, 0)), "true_primes_comb_pole_shifted": lam(u, comb(w, 0.2, 0.5))}
            print("C", res["C"], flush=True)
    a20 = {x["h"]: x["R"] for x in res["A"]["20.0"]}; a40 = {x["h"]: x["R"] for x in res["A"]["40.0"]}; B = {x["h"]: x for x in res["B"]}
    gates = {"G1": bool(g["G1"]), "G2": bool(g["G2a"] and g["G2b"]), "G3": bool(g["G3"])}
    preds = {"P1": bool(all(a20[h] <= 3 for h in (0.25, 0.28, 0.30)) and all(a20[h] >= 10 for h in (0.32, 0.34, 0.36, 0.40))),
             "P2": bool(a40[0.14] <= 3 and a40[0.15] <= 3),
             "P3": bool(all(B[h]["snapped_comb_pole"] >= -50 for h in (0.16, 0.2, 0.25))),
             "P4": bool(res["C"]["true_primes_comb_pole"] <= -300),
             "P5": bool(all(0.5 <= B[h]["snapped_comb_pole"] / B[h]["snapped_integer_pole"] <= 2 for h in (0.05, 0.1)))}
    res.update({"gates": gates, "predictions": preds})
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"gates": gates, "predictions": preds}))


if __name__ == "__main__":
    main()
