"""KS-92: curves of genus 2 over F_5 and F_7 through the form.

Protocol: audit/ks92-protocol-2026-12-16.md.
Run: python code/tohum92_cins2.py   ->   audit/ks92-results/results.json
"""
import json
from itertools import product
from math import acosh, log, pi, sqrt
from pathlib import Path

import numpy as np

import tohum55_weil_formu as t55
from tohum86_polinom import mobius
from tohum90_cisim import form, prime_atoms

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks92-results"
L = t55.LMAX
NU, W, T = t55.freqs(L)


def squarefree(f, p):
    """f: coefficients, highest first, monic. True if gcd(f, f') is constant over F_p."""
    a = list(f); n = len(a) - 1
    b = [(n - i) * c % p for i, c in enumerate(a[:-1])]
    while b and b[0] == 0:
        b.pop(0)
    while b:
        inv = pow(b[0], p - 2, p)
        while len(a) >= len(b):
            c = a[0] * inv % p
            a = [(x - c * y) % p for x, y in zip(a, b + [0] * (len(a) - len(b)))][1:]
        while a and a[0] == 0:
            a.pop(0)
        a, b = b, a
    return len(a) == 1


def counts(f, p, g, sq1, sq2):
    """Points of y^2 = f(x) over F_p and over F_p^2 (elements u + v sqrt(g)), with the point at infinity."""
    n1 = 1
    for x in range(p):
        v = 0
        for c in f:
            v = (v * x + c) % p
        n1 += sq1[v]
    n2 = 1
    for x in product(range(p), repeat=2):
        v = (0, 0)
        for c in f:
            v = ((v[0] * x[0] + g * v[1] * x[1] + c) % p, (v[0] * x[1] + v[1] * x[0]) % p)
        n2 += sq2.get(v, 0)
    return n1, n2


def power_sums(p, e1, e2, n):
    """Newton: power sums of the roots of x^4 - e1 x^3 + e2 x^2 - p e1 x + p^2."""
    e = [1, e1, e2, p * e1, p * p]; s = [4]
    for k in range(1, n + 1):
        v = sum((-1) ** (i - 1) * e[i] * s[k - i] for i in range(1, min(k, 4) + 1) if k - i >= 1 or (k - i == 0 and False))
        v += (-1) ** (k - 1) * k * e[k] if k <= 4 else 0
        s.append(v)
    return s


def curve_form(p, e1, e2):
    h = log(p); nmax = int(L / h + 1e-9); s = power_sums(p, e1, e2, nmax)
    N = [None] + [p ** n + 1 - s[n] for n in range(1, nmax + 1)]; B, ok = {}, True
    for d in range(1, nmax + 1):
        tot = sum(mobius(d // e) * N[e] for e in range(1, d + 1) if d % e == 0)
        B[d] = tot // d; ok &= tot % d == 0 and tot >= 0
    return form(p, prime_atoms(p, B), 4 * h), ok


def roots(p, e1, e2):
    return np.roots([1, -e1, e2, -p * e1, p * p])


def form_from_roots(p, al):
    h = log(p); nmax = int(L / h + 1e-9); x = h * np.arange(1, nmax + 1)
    c = np.array([h * float(np.sum(al ** n).real) * p ** (-n / 2) for n in range(1, nmax + 1)])
    im, dm = t55.atoms(W, L, x, c)
    return t55.lowner(NU, W, im, dm) + 4 * h * L * np.eye(len(W))


def main():
    res = {"A": {}, "B": [], "G2": []}; g1 = True
    for p in (5, 7):
        g = next(v for v in range(2, p) if pow(v, (p - 1) // 2, p) == p - 1)
        sq1 = [0] * p
        for y in range(p):
            sq1[y * y % p] += 1
        sq2 = {}
        for y in product(range(p), repeat=2):
            k = ((y[0] * y[0] + g * y[1] * y[1]) % p, 2 * y[0] * y[1] % p); sq2[k] = sq2.get(k, 0) + 1
        seen = {}
        for tail in product(range(p), repeat=5):
            f = (1,) + tail
            if squarefree(f, p):
                n1, n2 = counts(f, p, g, sq1, sq2); e1 = p + 1 - n1; e2x2 = e1 * e1 - (p * p + 1 - n2)
                assert e2x2 % 2 == 0
                seen[(e1, e2x2 // 2)] = seen.get((e1, e2x2 // 2), 0) + 1
        keys = sorted(seen); rows = []
        for e1, e2 in keys:
            G, ok = curve_form(p, e1, e2); g1 &= ok; ev = t55.eig(L, G); al = roots(p, e1, e2)
            th = np.abs(np.angle(al)); zeros = int(sum(1 for t in np.angle(al) for k in range(-300, 301) if abs((t + 2 * pi * k) / log(p)) <= 40))
            rows.append({"e1": e1, "e2": e2, "curves": seen[(e1, e2)], "lam_min": float(ev[0]), "lam_max": float(ev[-1]), "above_1e-6": int((ev > 1e-6).sum()),
                         "zeros_in_band": zeros, "max_abs_alpha_over_sqrtp_minus_1": float(np.abs(np.abs(al) / sqrt(p) - 1).max())})
        res["A"][str(p)] = {"curves": int(sum(seen.values())), "distinct": len(keys), "rows": rows}
        print(p, res["A"][str(p)]["curves"], len(keys), min(r["lam_min"] for r in rows), min(r["above_1e-6"] for r in rows), max(r["above_1e-6"] for r in rows), flush=True)
        for i in np.linspace(0, len(keys) - 1, 4).round().astype(int):
            e1, e2 = keys[i]; al = roots(p, e1, e2); th = np.sort(np.angle(al)[np.angle(al) > 1e-9])
            if len(th) < 2:
                th = np.sort(np.abs(np.angle(al)))[::2]
            h = log(p); k = np.arange(-int(1e5 * h / (2 * pi)), int(1e5 * h / (2 * pi)) + 1)
            gam = np.concatenate([(t + 2 * pi * k) / h for t in th])
            d = t55.eig(L, curve_form(p, e1, e2)[0] - t55.zero_side(L, gam))
            res["G2"].append({"p": p, "e1": e1, "e2": e2, "max_abs_difference": float(np.abs(d).max())}); print(res["G2"][-1], flush=True)
        for i in np.linspace(0, len(keys) - 1, 5).round().astype(int):
            e1, e2 = keys[i]; al = roots(p, e1, e2).astype(complex); j = int(np.argmax(np.angle(al))); jc = int(np.argmin(np.abs(al - np.conj(al[j])) + (np.arange(4) == j) * 1e9))
            row = {"p": p, "e1": e1, "e2": e2, "unchanged": float(t55.eig(L, form_from_roots(p, al))[0]), "epsilon": {}}
            for eps in (1e-2, 1e-4, 1e-6):
                b = al.copy(); phi = acosh(1 + eps); b[j], b[jc] = sqrt(p) * np.exp(phi), sqrt(p) * np.exp(-phi)
                row["epsilon"][str(eps)] = float(t55.eig(L, form_from_roots(p, b))[0])
            res["B"].append(row); print(row, flush=True)
    k90 = {5: -3.86e-4, 7: -2.36e-4}
    med = {p: float(np.median([x["epsilon"]["1e-06"] for x in res["B"] if x["p"] == p])) for p in (5, 7)}
    gates = {"G1": bool(g1), "G2": bool(max(x["max_abs_difference"] for x in res["G2"]) < 1e-4)}
    preds = {"P1": bool(all(r["lam_min"] >= -1e-8 for p in ("5", "7") for r in res["A"][p]["rows"])),
             "P2": bool(all(x["epsilon"]["0.0001"] < -1e-6 for x in res["B"])),
             "P3": bool(all(med[p] < 0 and 1 / 3 <= med[p] / k90[p] <= 3 for p in (5, 7))),
             "P4": bool(min(r["above_1e-6"] for r in res["A"]["5"]["rows"]) >= 73 and min(r["above_1e-6"] for r in res["A"]["7"]["rows"]) >= 86)}
    res.update({"median_eps_1e-6": {str(p): v for p, v in med.items()}, "gates": gates, "predictions": preds})
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"median": med, "gates": gates, "predictions": preds}))


if __name__ == "__main__":
    main()
