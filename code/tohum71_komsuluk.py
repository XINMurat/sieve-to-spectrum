"""KS-71: is the far-band gain of KS-70 the neighbourhood, or the number's own echo?

Protocol: audit/ks71-protocol-2026-12-14.md
Run: python code/tohum71_komsuluk.py   ->   audit/ks71-results/results.json
"""
import json
import math
from pathlib import Path

import numpy as np

from tohum70_sifirdan_yer import BINS, BLOCK, FLIP, NMAX, NMIN, PLANT_SEED, attribute, quantile_bins, score

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "audit" / "ks71-results"
BAND, WIDTHS, MIN_EACH = (0.04, 0.1), (10, 20, 40), 50
KS70 = {"Z": 0.1516, "planted": 0.0904}


def main():
    gamma = np.array(json.loads((ROOT / "audit/ks70-results/zeros-2000.json").read_text(encoding="utf-8")))
    top = float(gamma[-1])
    limit = NMAX + 100
    sieve = np.ones(limit + 1, dtype=bool); sieve[:2] = False
    for i in range(2, int(limit ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = False
    cum = np.concatenate([[0], np.cumsum(sieve)])               # cum[k] = primes below k

    cand = np.array([n for n in range(NMIN, NMAX) if math.gcd(n, 30) == 1])
    y_all = sieve[cand].astype(np.int64)
    a_all = attribute(cand, gamma)
    plant_all = (y_all ^ (np.random.default_rng(PLANT_SEED).random(len(y_all)) < FLIP)).astype(float) \
        + np.random.default_rng(1).uniform(0, 1e-9, len(y_all))
    r = top / (math.pi * cand)
    m = (r >= BAND[0]) & (r < BAND[1])
    n, y, a, plant = cand[m], y_all[m], a_all[m], plant_all[m]
    train = (np.arange(len(n)) // BLOCK) % 2 == 0

    rows = []

    def add(name, cell, n_cell):
        row = {"step": name, **score(cell, n_cell, y, train)}
        rows.append(row)
        print(f"{name:22s} base {row['base']:.4f}  net {row['net']:+.4f} (null sd {row['null_sd']:.4f}, max {row['null_max']:+.4f})  "
              f"fraction {row['fraction']:+.3f}  {row['shows_gain']}", flush=True)
        return row

    z = add("Z (zeros)", quantile_bins(a, train), BINS)
    planted = add("planted", quantile_bins(plant, train), BINS)
    others = {}
    for w in WIDTHS:
        inside = cum[n + w + 1] - cum[n - w]                    # primes in [n - w, n + w]; all are candidates, being above 5
        others[w] = (inside - y).astype(np.int64)
        add(f"O_{w} (others)", others[w], int(others[w].max()) + 1)
    for w in WIDTHS:
        s = others[w] + y
        add(f"S_{w} (with n)", s, int(s.max()) + 1)
    s20 = others[20] + y
    fake = add("shuffled S_20", s20[np.random.default_rng(0).permutation(len(s20))], int(s20.max()) + 1)

    strata = []
    for v in np.unique(others[20]).tolist():
        k = others[20] == v
        n_p, n_c = int((k & (y == 1)).sum()), int((k & (y == 0)).sum())
        if n_p >= MIN_EACH and n_c >= MIN_EACH:
            strata.append({"O_20": v, "primes": n_p, "non_primes": n_c, "mean_prime": float(a[k & (y == 1)].mean()),
                           "mean_non_prime": float(a[k & (y == 0)].mean())})
            print(f"O_20 = {v:2d}: primes {n_p:4d} mean {strata[-1]['mean_prime']:+.4f} | non-primes {n_c:4d} mean {strata[-1]['mean_non_prime']:+.4f}")

    by = {x["step"]: x for x in rows}
    s_net = [by[f"S_{w} (with n)"]["net"] for w in WIDTHS]
    gates = {"G1": bool(round(z["net"], 4) == KS70["Z"]), "G2": bool(round(planted["net"], 4) == KS70["planted"]), "G3": bool(not fake["shows_gain"])}
    preds = {"P1": bool(not any(by[f"O_{w} (others)"]["shows_gain"] for w in WIDTHS)), "P2": bool(any(0.10 <= v <= 0.23 for v in s_net)),
             "P3": bool(s_net[0] > s_net[1] > s_net[2]),
             "P4": bool(bool(strata) and all(t["mean_prime"] > t["mean_non_prime"] for t in strata))}
    res = {"band": list(BAND), "candidates": int(len(n)), "n_range": [int(n.min()), int(n.max())], "prime_rate": float(y.mean()),
           "rows": rows, "strata": strata, "gates": gates, "predictions": preds}
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"candidates": res["candidates"], "gates": gates, "predictions": preds}))


if __name__ == "__main__":
    main()
