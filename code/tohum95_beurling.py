"""KS-95: reading generators back from a real multiplicative system with a tolerance.

Protocol: audit/ks95-protocol-2026-12-16.md. No instrument; elementary arithmetic.
Run: python code/tohum95_beurling.py   ->   audit/ks95-results/results.json
"""
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks95-results"
XR, XG = 4_000_000, 300_000


def primes_to(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.flatnonzero(s)


def nearest(sorted_arr, pts):
    """Distance from each point to the nearest entry of a sorted array."""
    if len(sorted_arr) == 0:
        return np.full(len(pts), np.inf)
    i = np.clip(np.searchsorted(sorted_arr, pts), 1, len(sorted_arr) - 1) if len(sorted_arr) > 1 else np.zeros(len(pts), int)
    if len(sorted_arr) == 1:
        return np.abs(pts - sorted_arr[0])
    return np.minimum(np.abs(pts - sorted_arr[i - 1]), np.abs(pts - sorted_arr[i]))


def table_covered(E, eps):
    """The definition: elements (1 excluded, sorted) within eps of a product of two elements."""
    cov = np.zeros(len(E), bool)
    top = E[-1] + 1
    for m in range(len(E)):
        if E[m] * E[m] > top:
            break
        P = E[m] * E[m:]; P = np.sort(P[P <= top])
        cov |= nearest(P, E) <= eps
    return cov


def system_one_replaced(alpha, X):
    """Odd primes with alpha in place of 2. Returns generators, composites (sorted), all elements > 1 (sorted)."""
    odd = np.arange(3, X + 1, 2, dtype=float)
    podd = primes_to(X)[1:].astype(float)
    non = []
    a = alpha
    while a <= X:
        non.append(a * np.arange(1, int(X / a) + 1, 2, dtype=float)); a *= alpha
    non = np.sort(np.concatenate(non)); non = non[non <= X]
    non_comp = non[non != alpha]
    odd_comp = np.setdiff1d(odd, podd)
    gens = np.sort(np.append(podd, alpha))
    comps = np.sort(np.concatenate([non_comp, odd_comp]))
    return gens, comps, np.sort(np.concatenate([odd, non]))


def system_random(seed, X):
    p = primes_to(X + 1).astype(float)
    g = p + np.random.default_rng(seed).uniform(-0.3, 0.3, len(p))
    g = np.sort(g[g <= X])
    small, large = g[g * g <= X], g[g * g > X]
    val, cnt = np.array([1.0]), np.array([0])
    for q in small:
        nv, nc = val, cnt
        while True:
            keep = nv * q <= X
            if not keep.any():
                break
            nv, nc = nv[keep] * q, nc[keep] + 1
            val, cnt = np.concatenate([val, nv]), np.concatenate([cnt, nc])
    o = np.argsort(val); val, cnt = val[o], cnt[o]
    vs, cs = [val], [cnt]
    for q in large:
        k = np.searchsorted(val, X / q, side="right")
        vs.append(val[:k] * q); cs.append(cnt[:k] + 1)
    val, cnt = np.concatenate(vs), np.concatenate(cs)
    o = np.argsort(val); val, cnt = val[o], cnt[o]
    return val[cnt == 1], val[cnt >= 2], val[cnt >= 1]


def false_mask(gens, comps, eps):
    return nearest(comps, gens) <= eps


def main():
    res, gates = {}, {}
    # gates
    g, c, e = system_one_replaced(2.0, 200_000)
    gates["G1"] = bool(np.array_equal(g, primes_to(200_000).astype(float)) and not false_mask(g, c, 0.1).any())
    ok = True
    for g, c, e in (system_one_replaced(5 ** 0.5, 2000), system_random(0, 2000)):
        expect = np.isin(e, c) | np.isin(e, g[false_mask(g, c, 0.01)])
        ok &= bool((table_covered(e, 0.01) == expect).all())
    gates["G2"] = ok
    n = np.arange(1, int(1e5 ** (2 / 3)) + 1, dtype=float) ** 1.5
    pl = primes_to(len(n)).astype(float) ** 1.5
    gates["G3"] = bool(np.diff(n).min() >= 1 and not false_mask(pl, np.setdiff1d(n[1:], pl), 0.1).any())
    res["L"] = {"elements": int(len(n)), "smallest_gap": float(np.diff(n).min())}
    print(json.dumps(gates), flush=True)

    # arm R
    R = []
    for name, al in (("sqrt5", 5 ** 0.5), ("e-0.6", np.e - 0.6), ("3^0.7", 3 ** 0.7), ("2+pi/30", 2 + np.pi / 30)):
        g, c, e = system_one_replaced(al, XR)
        d = nearest(c, g)
        row = {"alpha_name": name, "alpha": float(al), "generators": int(len(g)), "elements": int(len(e)),
               "non_integer_density": float((len(e) - (XR - 1) // 2) / XR), "density_formula": float(1 / (2 * (al - 1))),
               "rates": {str(eps): {"false": int((d <= eps).sum()), "rate": float((d <= eps).mean()),
                                    "formula": float(eps / (al - 1)), "ratio": float((d <= eps).mean() / (eps / (al - 1)))}
                         for eps in (0.003, 0.01, 0.03)},
               "smallest_gap_up_to": {str(x): float(np.diff(e[e <= x]).min()) for x in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6, XR)}}
        R.append(row); print(row, flush=True)
    res["R"] = R

    # arm N
    Nn = []
    for j in range(2, 7):
        h = np.pi / 3 * 10.0 ** (-j); al = 2 + h
        g, c, e = system_one_replaced(al, XR)
        f = nearest(c, g) <= 0.01
        hi = g >= XR / 2
        row = {"j": j, "h": float(h), "false": int(f.sum()), "smallest_false": float(g[f][0]) if f.any() else None,
               "smallest_false_times_h": float(g[f][0] * h) if f.any() else None,
               "false_below_0.03_over_h": int(f[g < 0.03 / h].sum()), "generators_below_0.03_over_h": int((g < 0.03 / h).sum()),
               "rate_upper_half": float(f[hi].mean()), "plateau_formula": float(0.01 / (al - 1)),
               "rate_by_decade": {f"1e{k}-1e{k+1}": float(f[(g >= 10 ** k) & (g < 10 ** (k + 1))].mean()) for k in range(1, 6)}}
        Nn.append(row); print(row, flush=True)
    res["N"] = Nn

    # arm G
    eps_g = (0.003, 0.01, 0.03, 0.1)
    tot = {str(e_): [0, 0, 0.0] for e_ in eps_g}; G = []
    for seed in range(5):
        g, c, e = system_random(seed, XG)
        gh = g[g >= XG / 2]; rho = float((c >= XG / 2).sum() / (XG / 2))
        d = nearest(c, gh)
        row = {"seed": seed, "elements": int(len(e)), "generators": int(len(g)), "generators_upper_half": int(len(gh)),
               "composite_density_upper_half": rho, "smallest_gap": float(np.diff(e).min()),
               "rates": {str(e_): float((d <= e_).mean()) for e_ in eps_g}}
        for e_ in eps_g:
            t = tot[str(e_)]; t[0] += int((d <= e_).sum()); t[1] += len(gh); t[2] += len(gh) * (1 - np.exp(-2 * e_ * rho))
        G.append(row); print(row, flush=True)
    pooled = {k: {"false": v[0], "generators": v[1], "rate": v[0] / v[1], "formula": v[2] / v[1], "ratio": v[0] / v[2]} for k, v in tot.items()}
    res["G"] = {"seeds": G, "pooled": pooled}

    preds = {
        "P1": all(0.8 <= r["rates"][e_]["ratio"] <= 1.2 for r in R for e_ in r["rates"]),
        "P2": all(0.8 <= v["ratio"] <= 1.2 for v in pooled.values()),
        "P3": all(r["false_below_0.03_over_h"] == 0 for r in Nn),
        "P4": all(r["smallest_false_times_h"] is not None and 0.05 <= r["smallest_false_times_h"] <= 2 for r in Nn),
        "P5": bool(0.8 <= Nn[0]["rate_upper_half"] / Nn[0]["plateau_formula"] <= 1.2),
        "P6": all(r["smallest_gap_up_to"][str(XR)] < 1e-4 for r in R),
    }
    res["gates"], res["predictions"] = gates, preds
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"pooled": pooled, "gates": gates, "predictions": preds}, indent=1))


if __name__ == "__main__":
    main()
