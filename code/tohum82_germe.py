"""KS-82: all primes moved together.

Protocol: audit/ks82-protocol-2026-12-15.md. Instrument: tohum55_weil_formu, unchanged.
Run: python code/tohum82_germe.py   ->   audit/ks82-results/results.json
"""
import json
from math import log
from pathlib import Path

import numpy as np
import scipy.linalg as sl

from tohum55_weil_formu import LMAX, LS, XMAX, arch, atoms, freqs, lowner, pole, weights

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks82-results"
WINDOWS = (6.0, 8.0, 10.0, 12.0, LMAX)
ETAS = [s * 10.0 ** e for e in range(-8, 0) for s in (1, -1)]
PMAX = 1_200_000


def masses(primes, delta, keep_weights=False):
    """Positions and weights of the stretched system: g = p e^delta and its powers up to e^(LMAX)."""
    us, cs = [], []
    u = np.log(primes.astype(float)); k = 1
    while True:
        sel = k * (u + delta) <= LMAX + 1e-12
        if not sel.any():
            break
        v = u[sel] + delta
        us.append(k * v); cs.append((u[sel] if keep_weights else v) * np.exp(-k * (u[sel] if keep_weights else v) / 2))
        k += 1
    return np.concatenate(us), np.concatenate(cs)


def main():
    sv = np.ones(PMAX + 1, bool); sv[:2] = False
    for i in range(2, int(PMAX ** 0.5) + 1):
        if sv[i]:
            sv[i * i::i] = False
    primes = np.flatnonzero(sv)
    k55 = json.loads((ROOT / "audit/ks55-results/results.json").read_text(encoding="utf-8"))
    parts = {}
    for L in WINDOWS:
        nu, w, T = freqs(L)
        ip, dp = pole(w, L); ia, da = arch(w, L)
        parts[L] = (nu, w, T, L * T @ T.T, ip + ia, dp + da)

    def lam(L, delta, keep_weights=False):
        nu, w, T, M, i0, d0 = parts[L]
        im, dm = atoms(w, L, *masses(primes, delta, keep_weights))
        return float(sl.eigh(T @ lowner(nu, w, i0 - im, d0 - dm) @ T.T, M, eigvals_only=True)[0])

    u0, c0 = masses(primes, 0.0); ur, cr = weights(primes[primes <= XMAX])
    o0, o1 = np.argsort(u0), np.argsort(ur)
    g2 = len(u0) == len(ur) and float(max(np.abs(u0[o0] - ur[o1]).max(), np.abs(c0[o0] - cr[o1]).max())) < 1e-12
    base = {L: lam(L, 0.0) for L in WINDOWS}
    g1 = all(abs(base[L] - k55["A"]["lam_min"][LS.index(L)]) < 1e-9 for L in WINDOWS)
    A, Cw = [], []
    for eta in ETAS:
        d = log(1 + eta)
        A.append({"eta": eta, "lam_min": lam(LMAX, d), "lam_min_pure_translation": lam(LMAX, d, True)})
        print(f"A eta {eta:+.0e}  lam_min {A[-1]['lam_min']:+.4e}  pure {A[-1]['lam_min_pure_translation']:+.4e}", flush=True)
    B = []
    for L in WINDOWS:
        for eta in (1e-5, -1e-5, 1e-4, -1e-4):
            v = lam(L, log(1 + eta))
            B.append({"L": L, "eta": eta, "lam_min": v, "C": -v / abs(eta)})
            print(f"B L {L:6.3f} eta {eta:+.0e}  lam_min {v:+.4e}  C {-v / abs(eta):.3f}", flush=True)
    a = lambda eta, key="lam_min": next(r for r in A if r["eta"] == eta)[key]
    b = lambda L, eta: next(r for r in B if r["L"] == L and r["eta"] == eta)["C"]
    slopes = {}
    for s in (1, -1):
        xs = [10.0 ** e for e in range(-6, -2)]; ys = [-a(s * x) for x in xs]
        slopes[s] = float(np.polyfit(np.log(xs), np.log(ys), 1)[0]) if min(ys) > 0 else None
    cs = [b(L, 1e-5) for L in WINDOWS]
    slopeL = float(np.polyfit(WINDOWS, np.log(cs), 1)[0]) if min(cs) > 0 else None
    thr = {}
    for s in (1, -1):
        xs = np.array([10.0 ** e for e in range(-8, 0)]); ys = np.array([-a(s * x) for x in xs])
        j = np.flatnonzero(ys > 1e-6)
        thr[s] = None if not len(j) or j[0] == 0 or ys[j[0] - 1] <= 0 else float(
            np.exp(np.interp(log(1e-6), np.log(ys[j[0] - 1:j[0] + 1]), np.log(xs[j[0] - 1:j[0] + 1]))))
    small = [10.0 ** e for e in range(-8, -2)]
    ratio_ok = all(-a(x) > 0 and -a(-x) > 0 and 0.5 <= a(x) / a(-x) <= 2 for x in small)
    gates = {"G1": bool(g1), "G2": bool(g2)}
    preds = {"P1": bool(all(v is not None and 0.9 <= v <= 1.1 for v in slopes.values())),
             "P2": bool(all(1 <= -a(s * 1e-5) / 1e-5 <= 1000 for s in (1, -1))),
             "P3": bool(ratio_ok),
             "P4": bool(b(8.0, 1e-5) > 0 and b(LMAX, 1e-5) / b(8.0, 1e-5) >= 10),
             "P5": bool(slopeL is not None and 0.3 <= slopeL <= 0.7),
             "P6": bool(a(1e-5) < 0 and 0.5 <= a(1e-5, "lam_min_pure_translation") / a(1e-5) <= 2)}
    res = {"windows": list(WINDOWS), "base_lam_min": {str(L): base[L] for L in WINDOWS}, "A": A, "B": B,
           "slope_plus": slopes[1], "slope_minus": slopes[-1], "slope_lnC_vs_L": slopeL, "threshold_plus": thr[1], "threshold_minus": thr[-1],
           "gates": gates, "predictions": preds}
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({k: res[k] for k in ("slope_plus", "slope_minus", "slope_lnC_vs_L", "threshold_plus", "threshold_minus", "gates", "predictions")}))


if __name__ == "__main__":
    main()
