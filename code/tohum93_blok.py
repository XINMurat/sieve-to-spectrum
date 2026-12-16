"""KS-93: what fixes the smooth world's negative block; cutting against mixing.

Protocol: audit/ks93-protocol-2026-12-16.md. Instrument: tohum55_weil_formu.
Run: python code/tohum93_blok.py   ->   audit/ks93-results/results.json
"""
import json
from math import log, pi
from pathlib import Path

import mpmath as mp
import numpy as np
import scipy.linalg as sl

import tohum55_weil_formu as t55
from tohum91_duz import prime_powers

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks93-results"
LMAX = t55.LMAX
WINDOWS = (4.0, 6.0, 8.0, 10.0, 12.0, LMAX, 18.0, 24.0)
C0 = log(10 ** 4)


def mult(om):
    return float(mp.re(mp.digamma(mp.mpc(0.25, om / 2))) - mp.log(mp.pi) + 1 / (0.25 + om * om))


def piece(w, L, a, sg):
    """The density e^(sg u) du on (0, a] inside the window L, as (im, dg)."""
    A = sg + 1j * w
    s = (np.exp(A * a) - 1) / A; s1 = (np.exp(A * a) * (A * a - 1) + 1) / A ** 2
    return s.imag, 2 * (L * s - s1).real


def weighted_density(w, L, weight):
    """(im, dg) of the density weight(u) e^(u/2) du on (0, L], by Gauss-Legendre on panels of 0.01."""
    edges = np.linspace(0, L, int(np.ceil(L / 0.01)) + 1); h = np.diff(edges)[:, None]
    x, wt = np.polynomial.legendre.leggauss(8)
    u = (edges[:-1, None] + (x + 1) / 2 * h).ravel(); q = (wt / 2 * h).ravel() * weight(u) * np.exp(u / 2)
    im = np.array([np.sum(np.sin(om * u) * q) for om in w]); dg = np.array([2 * np.sum((L - u) * np.cos(om * u) * q) for om in w])
    return im, dg


def main():
    mp.mp.dps = 20
    k55 = json.loads((ROOT / "audit/ks55-results/results.json").read_text(encoding="utf-8"))
    k91 = json.loads((ROOT / "audit/ks91-results/results.json").read_text(encoding="utf-8"))
    om0 = float(mp.findroot(lambda x: mp.re(mp.digamma(mp.mpc(0.25, x / 2))) - mp.log(mp.pi) + 1 / (0.25 + x * x), 6.2)); m0 = mult(0.0)
    res = {"omega0": om0, "m0": m0, "A": []}

    def setup(L):
        nu, w, T = t55.freqs(L); ia, da = t55.arch(w, L); i2, d2 = piece(w, L, L, -0.5)
        return nu, w, T, L * T @ T.T, ia + i2, da + d2

    def eig(S, im, dm, vectors=False):
        nu, w, T, M, i0, d0 = S
        return sl.eigh(T @ t55.lowner(nu, w, i0 + im, d0 + dm) @ T.T, M, eigvals_only=not vectors)

    for L in WINDOWS:
        S = setup(L); ev = eig(S, 0 * S[1], 0 * S[1])
        res["A"].append({"L": L, "dimension": int(len(ev)), "lam_min": float(ev[0]), "gap_to_m0": float(ev[0] - m0), "negative": int((ev < -1e-6).sum()),
                         "predicted_count": om0 * L / pi})
        print("A", res["A"][-1], flush=True)
        if L == LMAX:
            K = (len(ev) - 1) // 2; ms = np.sort([mult(2 * pi * k / L) for k in range(-K, K + 1)])
            res["B"] = {"rms": float(np.sqrt(np.mean((ev - ms) ** 2))), "max_abs": float(np.abs(ev - ms).max()), "eigenvalues": ev.tolist(), "multiplier": ms.tolist()}
            print("B", res["B"]["rms"], res["B"]["max_abs"], flush=True)
    S = setup(LMAX); nu, w, T, M, i0, d0 = S; L = LMAX
    ua, ca = prime_powers(10 ** 6); full_d = piece(w, L, L, 0.5)

    def system(wa, jump=None):
        """Atoms with weight wa(u), density with weight 1 - wa(u). Returns (im, dm) of pole(+1/2) - primes.
        jump = (c, below): wa is a step at c, equal to `below` under it and 1 - below above it (amendment 1: closed formula)."""
        ia_, da_ = t55.atoms(w, L, ua, ca * wa(ua))
        if jump is None:
            iw, dw = weighted_density(w, L, lambda u: 1 - wa(u))
        else:
            c, below = jump; ic, dc = piece(w, L, c, 0.5)
            iw, dw = (full_d[0] - ic, full_d[1] - dc) if below == 1 else (ic, dc)
        return full_d[0] - ia_ - iw, full_d[1] - da_ - dw

    def meanfreq(wa, jump=None):
        ev, V = eig(S, *system(wa, jump), vectors=True); v = V[:, 0]; K = (len(v) - 1) // 2
        return float(ev[0]), float(np.sum(np.abs(v) ** 2 * np.abs(2 * pi * np.arange(-K, K + 1) / L)) / np.sum(np.abs(v) ** 2))

    g3i, g3d = weighted_density(w, L, lambda u: np.ones_like(u))
    g3 = float(max(np.abs(g3i - full_d[0]).max() / np.abs(full_d[0]).max(), np.abs(g3d - full_d[1]).max() / np.abs(full_d[1]).max()))
    res["C"] = []
    for t in (0, 0.25, 0.5, 0.75, 0.9, 0.99, 1):
        ia_, da_ = t55.atoms(w, L, ua, ca * t); ev = eig(S, (1 - t) * 0 + full_d[0] * t - ia_, full_d[1] * t - da_)
        res["C"].append({"t": t, "lam_min": float(ev[0]), "negative": int((ev < -1e-6).sum())}); print("C", res["C"][-1], flush=True)
    step = lambda c: (lambda u: (u <= c + 1e-12).astype(float))
    taper = lambda d: (lambda u: np.clip((C0 + d - u) / (2 * d), 0, 1)) if d > 0 else step(C0)
    res["D"] = []
    for d in (0, 0.25, 0.5, 1, 2, 4):
        lm, mf = meanfreq(taper(d), (C0, 1) if d == 0 else None); res["D"].append({"delta": d, "lam_min": lm, "mean_abs_frequency": mf}); print("D", res["D"][-1], flush=True)
    cuts = [float(eig(S, *system(step(c), (c, 1)))[0]) for c in np.linspace(C0 - 2, C0 + 2, 9)]
    res["D_cuts_delta2"] = {"positions": np.linspace(C0 - 2, C0 + 2, 9).tolist(), "lam_min": cuts, "mean": float(np.mean(cuts))}; print("cuts", cuts, flush=True)
    all_on = float(eig(S, *system(lambda u: np.ones_like(u)))[0])
    res["E"] = []
    for Y in (10, 100, 1000, 10 ** 4):
        lm, mf = meanfreq(lambda u, c=log(Y): (u > c + 1e-12).astype(float), (log(Y), 0)); res["E"].append({"Y": Y, "lam_min": lm, "mean_abs_frequency": mf}); print("E", res["E"][-1], flush=True)
    A = res["A"]; Cc = {x["t"]: x["lam_min"] for x in res["C"]}; D = [x["lam_min"] for x in res["D"]]
    ref = k55["A"]["lam_min"][-1]; smooth = next(x for x in k91["A"] if x["band"] == 40.0)["lam_min"]
    gates = {"G1": bool(abs(Cc[1] - ref) < 1e-9 and abs(all_on - ref) < 1e-9 and abs(Cc[0] - smooth) < 1e-9),
             "G2": bool(abs(D[0] - next(x for x in k91["C"] if x["Y"] == 10 ** 4)["lam_min"]) < 1e-6), "G3": bool(g3 < 1e-9)}
    big = [x for x in A if x["L"] >= 6]
    preds = {"P1": bool(all(x["gap_to_m0"] > 0 for x in A) and all(b["gap_to_m0"] < a["gap_to_m0"] for a, b in zip(big[:-1], big[1:]))),
             "P2": bool(all(abs(x["negative"] - x["predicted_count"]) <= 2 for x in A)), "P3": bool(res["B"]["rms"] < 0.05),
             "P4": bool(all(Cc[t] >= (1 - t) * Cc[0] - 1e-9 for t in Cc)), "P5": bool(res["D"][4]["lam_min"] > -1.5),
             "P6": bool(all(b >= a - 1e-9 for a, b in zip(D[:-1], D[1:])))}
    res.update({"quadrature_check": g3, "all_on": all_on, "gates": gates, "predictions": preds})
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"omega0": om0, "m0": m0, "g3": g3, "gates": gates, "predictions": preds}))


if __name__ == "__main__":
    main()
