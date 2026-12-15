"""KS-80: robustness of composites under structureless deformation.

Protocol: audit/ks80-protocol-2026-12-15.md. No instrument; elementary arithmetic.
Run: python code/tohum80_dayaniklilik.py   ->   audit/ks80-results/results.json
"""
import json
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks80-results"
N, EPS, TRIALS = 2000, 0.01, 200
DELTAS = np.logspace(-6, -1, 16)
C = np.arange(2, N + 1)


def covered(x):
    cov = np.zeros(len(x), bool)
    for m in range(len(x)):
        if x[m] * x[m] > N + 1:
            break
        P = x[m] * x[m:]; P = P[P <= N + 0.4]
        k = np.rint(P).astype(int) - 2
        ok = (k >= 0) & (k < len(x)); k, P = k[ok], P[ok]
        cov[k[np.abs(P - x[k]) <= EPS]] = True
    return cov


def main():
    isp = np.ones(N + 1, bool); isp[:2] = False
    w = np.full(N + 1, np.inf); f1 = np.full(N + 1, np.inf)
    for M in range(2, int(N ** 0.5) + 1):
        if isp[M]:
            isp[M * M::M] = False
        for Nn in range(M, N // M + 1):
            c = M * Nn
            w[c] = min(w[c], 2 * M if M == Nn else Nn)
            f1[c] = min(f1[c], abs((M - 2) * (Nn - 2) - 2))
    prime, comp = isp[C], ~isp[C]
    g1 = int((~covered(C.astype(float))).sum()), bool((~covered(C.astype(float)) == prime).all())
    U = [np.random.default_rng(s).uniform(-1, 1, len(C)) for s in range(TRIALS)]
    freq = np.zeros((len(DELTAS), len(C)))
    for j, d in enumerate(DELTAS):
        for u in U:
            freq[j] += covered(C + d * u)
        freq[j] /= TRIALS
        print(f"delta {d:.2e}  composites covered on average {freq[j][comp].mean():.3f}  primes {freq[j][prime].mean():.3f}", flush=True)
    rob = np.full(len(C), np.nan); state = np.array(["in"] * len(C), dtype=object)
    ld = np.log(DELTAS)
    for i in range(len(C)):
        f = freq[:, i]
        if f[0] < 0.5:
            state[i] = "below"; continue
        j = np.flatnonzero(f < 0.5)
        if not len(j):
            state[i] = "above"; continue
        j = j[0]
        rob[i] = np.exp(ld[j - 1] + (f[j - 1] - 0.5) / (f[j - 1] - f[j]) * (ld[j] - ld[j - 1]))
    sel = comp & (state == "in")
    ratio = rob[sel] * w[C][sel] / EPS
    rho_w = float(spearmanr(rob[sel], 1 / w[C][sel]).correlation)
    with np.errstate(divide="ignore"):
        rho_f1 = float(spearmanr(rob[sel], EPS / f1[C][sel]).correlation)
    big = sel & (C >= 1000)
    order = C[big][np.argsort(rob[big])]
    least, most = order[:10], order[-10:]
    twice_or_thrice = lambda c: (c % 2 == 0 and isp[c // 2]) or (c % 3 == 0 and isp[c // 3])
    pfrac = float((freq[:, prime].max(axis=0) < 0.15).mean())
    gates = {"G1": bool(g1 == (303, True)), "G2": bool((freq[0][comp] == 1.0).all())}
    preds = {"P1": bool(((ratio >= 1) & (ratio <= 4)).mean() >= 0.8), "P2": bool(rho_w >= 0.95), "P3": bool(pfrac >= 0.95),
             "P4": bool(rho_f1 < 0.5), "P5": bool(all(twice_or_thrice(int(c)) for c in least) and all(w[c] <= 50 for c in most))}
    res = {"N": N, "eps": EPS, "trials": TRIALS, "deltas": DELTAS.tolist(),
           "mean_cover_composites": freq[:, comp].mean(axis=1).tolist(), "mean_cover_primes": freq[:, prime].mean(axis=1).tolist(),
           "states": {s: int((comp & (state == s)).sum()) for s in ("in", "above", "below")},
           "ratio_quantiles": {q: float(np.quantile(ratio, float(q))) for q in ("0.05", "0.25", "0.5", "0.75", "0.95")},
           "share_ratio_1_to_4": float(((ratio >= 1) & (ratio <= 4)).mean()), "spearman_w": rho_w, "spearman_f1": rho_f1,
           "primes_share_below_0.15": pfrac, "least_robust": [int(c) for c in least], "most_robust": [int(c) for c in most],
           "table": [{"c": int(c), "w": float(w[c]), "robustness": None if np.isnan(r) else float(r), "state": str(s)}
                     for c, r, s, k in zip(C, rob, state, comp) if k],
           "gates": gates, "predictions": preds}
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({k: res[k] for k in ("states", "ratio_quantiles", "share_ratio_1_to_4", "spearman_w", "spearman_f1",
                                          "primes_share_below_0.15", "least_robust", "most_robust", "gates", "predictions")}, indent=1))


if __name__ == "__main__":
    main()
