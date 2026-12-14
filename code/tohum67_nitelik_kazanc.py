"""KS-67: do attributes of a prime narrow the place of the next one beyond its density?

Protocol: audit/ks67-protocol-2026-12-14.md (and its amendment of the same day on gate G4).
Run: python code/tohum67_nitelik_kazanc.py [LO HI]   ->   audit/ks67-results/results.json
"""
import json
import math
import sys
from pathlib import Path

import numpy as np

OUT = Path(__file__).resolve().parent.parent / "audit" / "ks67-results"
LO, HI = 10 ** 7, 3 * 10 ** 7
BLOCK, GCAP, PGCAP, BINS, SHUFFLES, MARGIN, FLIP, PLANT_SEED = 1000, 100, 60, 16, 20, 0.0005, 0.45, 12345
PI_TABLE = {10 ** 7: 664579, 3 * 10 ** 7: 1857859}       # from general knowledge; gate G1 checks the sieve against them


def sieve(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return s


def trial(n):
    return n > 1 and all(n % d for d in range(2, math.isqrt(n) + 1))


def fermat_bin(primes, base):
    out = np.empty(len(primes), dtype=np.int64)
    for i, p in enumerate(primes.tolist()):
        q = ((pow(base, p - 1, p * p) - 1) // p) % p
        out[i] = q * BINS // p
    return out


def cross_entropy(cell, cls, train, n_cls):
    """Bits per test prime; counts from the training primes, one pseudo-count per class."""
    n_cell = int(cell.max()) + 1
    counts = np.bincount(cell[train] * n_cls + cls[train], minlength=n_cell * n_cls).reshape(n_cell, n_cls)
    total = counts.sum(axis=1)
    test = ~train
    prob = (counts[cell[test], cls[test]] + 1) / (total[cell[test]] + n_cls)
    return float(-np.log2(prob).mean())


def dense(*cols):
    """One cell index from several attribute columns."""
    cell = np.zeros(len(cols[0]), dtype=np.int64)
    for c in cols:
        _, inv = np.unique(c, return_inverse=True)
        cell = cell * (int(inv.max()) + 1) + inv
    return np.unique(cell, return_inverse=True)[1]


def main(lo, hi):
    s = sieve(hi + 2000)
    allp = np.flatnonzero(s)
    i0, i1 = np.searchsorted(allp, lo, side="right"), np.searchsorted(allp, hi, side="left")
    p = allp[i0:i1]
    gap, prev = allp[i0 + 1:i1 + 1] - p, p - allp[i0 - 1:i1 - 1]

    # G1: the sieve against a second method and against the tabulated counts
    rng = np.random.default_rng(0)
    sample = rng.integers(lo, hi, 2000).tolist()
    g1_sample = all(bool(s[n]) == trial(n) for n in sample)
    expected = PI_TABLE.get(hi, None) and PI_TABLE.get(lo, None) and PI_TABLE[hi] - PI_TABLE[lo]
    g1 = g1_sample and (expected is None or len(p) == expected)

    g = np.minimum(gap, GCAP + 2)
    classes, cls = np.unique(g, return_inverse=True)
    train = (np.arange(len(p)) // BLOCK) % 2 == 0
    assert set(np.unique(cls[~train])) <= set(np.unique(cls[train])), "a test class is absent from training"
    n_cls = len(classes)

    r30, r210, pg = p % 30, p % 210, np.minimum(prev, PGCAP + 2)
    f2, f3 = fermat_bin(p, 2), fermat_bin(p, 3)
    above = g > np.median(g)
    plant = above ^ (np.random.default_rng(PLANT_SEED).random(len(p)) < FLIP)
    zero = np.zeros(len(p), dtype=np.int64)

    # (name, base columns, added columns)
    steps = [("R30 over B0", [zero], [r30]), ("R210 over R30", [r30], [r210]), ("PG over R210", [r210], [pg]),
             ("F2 over R210", [r210], [f2]), ("F3 over R210", [r210], [f3]), ("F2+F3 over R210", [r210], [f2, f3]),
             ("planted over R210", [r210], [plant.astype(np.int64)])]
    rows = []
    for name, base, added in steps:
        h_base = cross_entropy(dense(*base), cls, train, n_cls)
        h_full = cross_entropy(dense(*base, *added), cls, train, n_cls)
        nulls = []
        for seed in range(SHUFFLES):
            perm = np.random.default_rng(seed).permutation(len(p))
            nulls.append(h_base - cross_entropy(dense(*base, *[a[perm] for a in added]), cls, train, n_cls))
        gain = h_base - h_full
        rows.append({"step": name, "h_base": h_base, "h_full": h_full, "gain": gain, "null_max": max(nulls), "null_min": min(nulls),
                     "shows_gain": gain > max(nulls) + MARGIN})
        print(f"{name:20s} base {h_base:.5f}  full {h_full:.5f}  gain {gain:+.5f}  null [{min(nulls):+.5f}, {max(nulls):+.5f}]  {rows[-1]['shows_gain']}")

    by = {r["step"]: r for r in rows}
    planted = by["planted over R210"]
    gates = {"G1": bool(g1), "G2": bool(0.0036 <= planted["gain"] <= 0.0144 and planted["shows_gain"]),
             "G3": bool(by["R30 over B0"]["shows_gain"]),
             "G4_as_registered": bool(all(abs(v) < 0.002 for r in rows for v in (r["null_max"], r["null_min"]))),
             "G4_amended": bool(all(r["null_max"] < 0.002 for r in rows))}
    table_gain = by["R30 over B0"]["gain"] + by["R210 over R30"]["gain"]
    nonper = ["PG over R210", "F2 over R210", "F3 over R210", "F2+F3 over R210"]
    preds = {"P1": bool(by["R30 over B0"]["gain"] >= 0.2), "P2": bool(by["R210 over R30"]["gain"] >= 0.03),
             "P3": bool(by["PG over R210"]["shows_gain"]),
             "P4": bool(not any(by[k]["shows_gain"] for k in nonper[1:])),
             "P5": bool(max(by[k]["gain"] for k in nonper) < table_gain / 10)}
    result = {"range": [lo, hi], "primes": int(len(p)), "train": int(train.sum()), "test": int((~train).sum()), "classes": int(n_cls),
              "plant_balance": float(above.mean()), "g1_sample": bool(g1_sample), "g1_expected": expected,
              "table_gain": table_gain, "rows": rows, "gates": gates, "predictions": preds}
    print(json.dumps({k: result[k] for k in ("primes", "train", "test", "classes", "plant_balance", "gates", "predictions")}))
    return result


if __name__ == "__main__":
    lo, hi = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) == 3 else (LO, HI)
    res = main(lo, hi)
    OUT.mkdir(exist_ok=True)
    name = "results.json" if (lo, hi) == (LO, HI) else f"results-{lo}-{hi}.json"
    (OUT / name).write_text(json.dumps(res, indent=1), encoding="utf-8")
