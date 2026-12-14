"""KS-68, post-hoc diagnostic: is the gain of the cubic attributes a leak through the shuffle?

Written after the run. C2 and C3 are 0 whenever p is not 1 mod 3, and p mod 3 is part of the base R210. A shuffle
across all primes breaks that tie: the shuffled attribute splits every cell in three, the real one splits half the
cells in two, so the real one pays less for its cells and looks like a gain. Here the attribute is shuffled inside
each base cell, which keeps the tie.

Run: python code/tohum68_tanilama.py   ->   audit/ks68-results/diagnostic.json
"""
import json
from pathlib import Path

import numpy as np

from tohum67_nitelik_kazanc import BLOCK, FLIP, GCAP, PLANT_SEED, fermat_bin, sieve
from tohum68_nitelik_net import HI, LO, OUT, SHUFFLES, code, cubic, entropy


def within(a, b, rng):
    """Shuffle a inside each value of b."""
    out = np.empty_like(a)
    out[np.argsort(b, kind="stable")] = a[np.lexsort((rng.random(len(a)), b))]
    return out


def main():
    allp = np.flatnonzero(sieve(HI + 2000))
    i0, i1 = np.searchsorted(allp, LO, side="right"), np.searchsorted(allp, HI, side="left")
    p = allp[i0:i1]
    g = np.minimum(allp[i0 + 1:i1 + 1] - p, GCAP + 2)
    _, cls = np.unique(g, return_inverse=True)
    n_cls = int(cls.max()) + 1
    train = (np.arange(len(p)) // BLOCK) % 2 == 0
    r210 = p % 210
    c2, c3, f2 = cubic(p, 2), cubic(p, 3), fermat_bin(p, 2)
    plant = ((g > np.median(g)) ^ (np.random.default_rng(PLANT_SEED).random(len(p)) < FLIP)).astype(np.int64)
    b, nb = code(r210)
    h_base = entropy(b, nb, cls, n_cls, train)
    rows = []
    for name, added in [("C2", [c2]), ("C3", [c3]), ("C2+C3", [c2, c3]), ("F2", [f2]), ("planted", [plant])]:
        a, na = code(*added)
        raw = h_base - entropy(b * na + a, nb * na, cls, n_cls, train)
        nulls = [h_base - entropy(b * na + within(a, b, np.random.default_rng(s)), nb * na, cls, n_cls, train) for s in range(SHUFFLES)]
        row = {"step": name + " over R210, shuffled inside each R210 class", "raw": raw, "null_mean": float(np.mean(nulls)),
               "null_sd": float(np.std(nulls)), "null_max": max(nulls), "net": raw - float(np.mean(nulls))}
        rows.append(row)
        print(f"{name:8s} raw {raw:+.5f}  null {row['null_mean']:+.5f} +- {row['null_sd']:.5f}  max {row['null_max']:+.5f}  net {row['net']:+.5f}", flush=True)
    (OUT / "diagnostic.json").write_text(json.dumps({"range": [LO, HI], "rows": rows}, indent=1) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
