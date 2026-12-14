"""KS-69: KS-68 with every shuffle made inside the base, on a new range.

Protocol: audit/ks69-protocol-2026-12-14.md
Run: python code/tohum69_taban_ici.py [LO HI]   ->   audit/ks69-results/results.json
"""
import json
import sys
from pathlib import Path

import numpy as np

from tohum67_nitelik_kazanc import BLOCK, FLIP, GCAP, PGCAP, PLANT_SEED, fermat_bin, sieve, trial
from tohum68_nitelik_net import FLOOR, SHUFFLES, code, cubic, entropy
from tohum68_tanilama import within

OUT = Path(__file__).resolve().parent.parent / "audit" / "ks69-results"
LO, HI = 7 * 10 ** 7, 9 * 10 ** 7
EMPTY_SEED = 54321


def score(base, added, cls, n_cls, train, skip_seed=None):
    b, nb = code(*base)
    a, na = code(*added)
    h_base = entropy(b, nb, cls, n_cls, train)
    raw = h_base - entropy(b * na + a, nb * na, cls, n_cls, train)
    nulls = [h_base - entropy(b * na + within(a, b, np.random.default_rng(s)), nb * na, cls, n_cls, train)
             for s in range(SHUFFLES) if s != skip_seed]
    net = raw - float(np.mean(nulls))
    return {"h_base": h_base, "raw": raw, "null_mean": float(np.mean(nulls)), "null_sd": float(np.std(nulls)), "null_max": max(nulls),
            "net": net, "shows_gain": bool(net >= FLOOR and raw > max(nulls))}


def main(lo, hi):
    s = sieve(hi + 2000)
    allp = np.flatnonzero(s)
    i0, i1 = np.searchsorted(allp, lo, side="right"), np.searchsorted(allp, hi, side="left")
    p = allp[i0:i1]
    gap, prev = allp[i0 + 1:i1 + 1] - p, p - allp[i0 - 1:i1 - 1]
    g1 = all(bool(s[n]) == trial(n) for n in np.random.default_rng(0).integers(lo, hi, 2000).tolist())
    del s, allp

    g = np.minimum(gap, GCAP + 2)
    classes, cls = np.unique(g, return_inverse=True)
    n_cls = len(classes)
    train = (np.arange(len(p)) // BLOCK) % 2 == 0
    assert set(np.unique(cls[~train])) <= set(np.unique(cls[train])), "a test class is absent from training"

    zero = np.zeros(len(p), dtype=np.int64)
    r30, r210, pg = p % 30, p % 210, np.minimum(prev, PGCAP + 2)
    f2, f3, c2, c3 = fermat_bin(p, 2), fermat_bin(p, 3), cubic(p, 2), cubic(p, 3)
    one = p % 3 == 1
    plant = ((g > np.median(g)) ^ (np.random.default_rng(PLANT_SEED).random(len(p)) < FLIP)).astype(np.int64)
    tied_plant = np.where(one, plant + 1, 0)
    tied_empty = np.where(one, np.random.default_rng(EMPTY_SEED).integers(1, 3, len(p)), 0)
    f2_fake = within(f2, code(r210)[0], np.random.default_rng(0))

    steps = [("R30 over B0", [zero], [r30], None), ("R210 over R30", [r30], [r210], None), ("PG over R210", [r210], [pg], None),
             ("F2 over R210", [r210], [f2], None), ("F3 over R210", [r210], [f3], None), ("F2+F3 over R210", [r210], [f2, f3], None),
             ("C2 over R210", [r210], [c2], None), ("C3 over R210", [r210], [c3], None), ("C2+C3 over R210", [r210], [c2, c3], None),
             ("planted over R210", [r210], [plant], None), ("tied planted over R210", [r210], [tied_plant], None),
             ("tied empty over R210", [r210], [tied_empty], None), ("false alarm (shuffled F2) over R210", [r210], [f2_fake], 0)]
    rows = []
    for name, base, added, skip in steps:
        r = {"step": name, **score(base, added, cls, n_cls, train, skip)}
        rows.append(r)
        print(f"{name:36s} raw {r['raw']:+.5f}  null {r['null_mean']:+.5f} +- {r['null_sd']:.5f}  net {r['net']:+.5f}  {r['shows_gain']}", flush=True)

    by = {r["step"]: r for r in rows}
    pl, tp = by["planted over R210"], by["tied planted over R210"]
    gates = {"G1": bool(g1), "G2": bool(pl["shows_gain"] and 0.004 <= pl["net"] <= 0.010),
             "G3": bool(tp["shows_gain"] and 0.0015 <= tp["net"] <= 0.006),
             "G4": bool(not by["tied empty over R210"]["shows_gain"] and not by["false alarm (shuffled F2) over R210"]["shows_gain"]),
             "G5": bool(by["R30 over B0"]["shows_gain"])}
    table = by["R30 over B0"]["net"] + by["R210 over R30"]["net"]
    fermat, cube = ["F2 over R210", "F3 over R210", "F2+F3 over R210"], ["C2 over R210", "C3 over R210", "C2+C3 over R210"]
    preds = {"K1": bool(by["R30 over B0"]["net"] >= 0.8), "K2": bool(by["R210 over R30"]["net"] >= 0.2),
             "P1": bool(not any(by[k]["shows_gain"] for k in cube)), "P2": bool(not any(by[k]["shows_gain"] for k in fermat)),
             "P3": bool(by["PG over R210"]["shows_gain"]), "P4": bool(by["PG over R210"]["net"] < 0.04),
             "P5": bool(max(by[k]["net"] for k in fermat + cube) < table / 1000)}
    res = {"range": [lo, hi], "primes": int(len(p)), "train": int(train.sum()), "test": int((~train).sum()), "classes": int(n_cls),
           "table_net": table, "rows": rows, "gates": gates, "predictions": preds}
    print(json.dumps({k: res[k] for k in ("primes", "classes", "table_net", "gates", "predictions")}))
    return res


if __name__ == "__main__":
    lo, hi = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) == 3 else (LO, HI)
    result = main(lo, hi)
    OUT.mkdir(exist_ok=True)
    name = "results.json" if (lo, hi) == (LO, HI) else f"results-{lo}-{hi}.json"
    (OUT / name).write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8", newline="\n")
