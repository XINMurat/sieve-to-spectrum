"""KS-68: KS-67 with gains read net of the shuffled mean, on a disjoint range.

Protocol: audit/ks68-protocol-2026-12-14.md
Run: python code/tohum68_nitelik_net.py [LO HI]   ->   audit/ks68-results/results.json
"""
import json
import math
import sys
from pathlib import Path

import numpy as np

from tohum67_nitelik_kazanc import BINS, BLOCK, FLIP, GCAP, PGCAP, PLANT_SEED, fermat_bin, sieve, trial

OUT = Path(__file__).resolve().parent.parent / "audit" / "ks68-results"
LO, HI = 3 * 10 ** 7, 5 * 10 ** 7
SHUFFLES, FLOOR, LBINS = 100, 0.0005, 8
EXPECTED = {(LO, HI): 3001134 - 1857859}                  # pi(5e7) from memory, unverified; see gate G1


def code(*cols):
    """Dense integer code of several attribute columns, and the number of codes."""
    cell = np.zeros(len(cols[0]), dtype=np.int64)
    for c in cols:
        _, inv = np.unique(c, return_inverse=True)
        cell = cell * (int(inv.max()) + 1) + inv
    uniq, inv = np.unique(cell, return_inverse=True)
    return inv, len(uniq)


def entropy(cell, n_cell, cls, n_cls, train):
    counts = np.bincount(cell[train] * n_cls + cls[train], minlength=n_cell * n_cls).reshape(n_cell, n_cls)
    total = counts.sum(axis=1)
    test = ~train
    return float(-np.log2((counts[cell[test], cls[test]] + 1) / (total[cell[test]] + n_cls)).mean())


def cubic(primes, base):
    out = np.zeros(len(primes), dtype=np.int64)
    for i, p in enumerate(primes.tolist()):
        if p % 3 == 1:
            out[i] = 1 if pow(base, (p - 1) // 3, p) == 1 else 2
    return out


def score(base, added, cls, n_cls, train, skip_seed=None):
    """Raw gain, shuffled gains, net gain and the verdict for one step."""
    b, nb = code(*base)
    a, na = code(*added)
    h_base = entropy(b, nb, cls, n_cls, train)
    raw = h_base - entropy(b * na + a, nb * na, cls, n_cls, train)
    nulls = []
    for seed in range(SHUFFLES):
        if seed == skip_seed:
            continue
        perm = np.random.default_rng(seed).permutation(len(a))
        nulls.append(h_base - entropy(b * na + a[perm], nb * na, cls, n_cls, train))
    net = raw - float(np.mean(nulls))
    return {"h_base": h_base, "raw": raw, "null_mean": float(np.mean(nulls)), "null_sd": float(np.std(nulls)), "null_max": max(nulls),
            "net": net, "shows_gain": bool(net >= FLOOR and raw > max(nulls))}


def main(lo, hi):
    s = sieve(hi + 2000)
    allp = np.flatnonzero(s)
    i0, i1 = np.searchsorted(allp, lo, side="right"), np.searchsorted(allp, hi, side="left")
    p = allp[i0:i1]
    gap, prev = allp[i0 + 1:i1 + 1] - p, p - allp[i0 - 1:i1 - 1]
    sample = np.random.default_rng(0).integers(lo, hi, 2000).tolist()
    g1_sample = all(bool(s[n]) == trial(n) for n in sample)
    del s, allp

    g = np.minimum(gap, GCAP + 2)
    classes, cls = np.unique(g, return_inverse=True)
    n_cls = len(classes)
    train = (np.arange(len(p)) // BLOCK) % 2 == 0
    assert set(np.unique(cls[~train])) <= set(np.unique(cls[train])), "a test class is absent from training"

    zero = np.zeros(len(p), dtype=np.int64)
    r30, r210, pg = p % 30, p % 210, np.minimum(prev, PGCAP + 2)
    logp = np.log(p.astype(float))
    size = np.minimum(((logp - math.log(lo)) / (math.log(hi) - math.log(lo)) * LBINS).astype(np.int64), LBINS - 1)
    f2, f3, c2, c3 = fermat_bin(p, 2), fermat_bin(p, 3), cubic(p, 2), cubic(p, 3)
    above = g > np.median(g)
    plant = (above ^ (np.random.default_rng(PLANT_SEED).random(len(p)) < FLIP)).astype(np.int64)
    f2_fake = f2[np.random.default_rng(0).permutation(len(p))]

    steps = [("R30 over B0", [zero], [r30], None), ("R210 over R30", [r30], [r210], None), ("L over R210", [r210], [size], None),
             ("PG over R210", [r210], [pg], None), ("F2 over R210", [r210], [f2], None), ("F3 over R210", [r210], [f3], None),
             ("F2+F3 over R210", [r210], [f2, f3], None), ("C2 over R210", [r210], [c2], None), ("C3 over R210", [r210], [c3], None),
             ("C2+C3 over R210", [r210], [c2, c3], None), ("planted over R210", [r210], [plant], None),
             ("false alarm (shuffled F2) over R210", [r210], [f2_fake], 0)]
    rows = []
    for name, base, added, skip in steps:
        r = {"step": name, **score(base, added, cls, n_cls, train, skip)}
        rows.append(r)
        print(f"{name:36s} raw {r['raw']:+.5f}  null {r['null_mean']:+.5f} ± {r['null_sd']:.5f}  net {r['net']:+.5f}  {r['shows_gain']}", flush=True)

    by = {r["step"]: r for r in rows}
    expected = EXPECTED.get((lo, hi))
    planted = by["planted over R210"]
    gates = {"G1_sample": bool(g1_sample), "G1_count": None if expected is None else bool(len(p) == expected),
             "G2": bool(planted["shows_gain"] and 0.004 <= planted["net"] <= 0.010), "G3": bool(by["R30 over B0"]["shows_gain"]),
             "G4": bool(not by["false alarm (shuffled F2) over R210"]["shows_gain"])}
    table = by["R30 over B0"]["net"] + by["R210 over R30"]["net"]
    fermat, cube = ["F2 over R210", "F3 over R210", "F2+F3 over R210"], ["C2 over R210", "C3 over R210", "C2+C3 over R210"]
    preds = {"K1": bool(by["R30 over B0"]["net"] >= 0.8), "K2": bool(by["R210 over R30"]["net"] >= 0.2), "K3": bool(by["PG over R210"]["net"] >= 0.03),
             "P1": bool(not any(by[k]["shows_gain"] for k in fermat)), "P2": bool(not any(by[k]["shows_gain"] for k in cube)),
             "P3": bool(by["L over R210"]["net"] < 0.005), "P4": bool(max(by[k]["net"] for k in fermat + cube) < table / 100)}
    res = {"range": [lo, hi], "primes": int(len(p)), "expected": expected, "train": int(train.sum()), "test": int((~train).sum()),
           "classes": int(n_cls), "plant_balance": float(above.mean()), "table_net": table, "rows": rows, "gates": gates, "predictions": preds}
    print(json.dumps({k: res[k] for k in ("primes", "expected", "classes", "gates", "predictions")}))
    return res


if __name__ == "__main__":
    lo, hi = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) == 3 else (LO, HI)
    result = main(lo, hi)
    OUT.mkdir(exist_ok=True)
    name = "results.json" if (lo, hi) == (LO, HI) else f"results-{lo}-{hi}.json"
    (OUT / name).write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8", newline="\n")
