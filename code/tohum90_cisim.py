"""KS-90: the line and elliptic curves over a finite field through the form of KS-55.

Protocol: audit/ks90-protocol-2026-12-15.md.
Run: python code/tohum90_cisim.py   ->   audit/ks90-results/results.json
"""
import json
from math import acos, floor, log, pi, sqrt
from pathlib import Path

import numpy as np

import tohum55_weil_formu as t55
from tohum86_polinom import count_fp, gauss, mobius

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks90-results"
L = t55.LMAX
NU, W, T = t55.freqs(L)


def prime_atoms(q, counts):
    """Positions and weights of primes with counts[d] primes of degree d, and their powers, up to L."""
    h = log(q); us, cs = [], []
    for d, n in counts.items():
        k = 1
        while k * d * h <= L + 1e-12:
            us.append(k * d * h); cs.append(n * d * h * q ** (-k * d / 2)); k += 1
    return np.array(us), np.array(cs)


def pole_atoms(q):
    h = log(q); x = h * np.arange(1, int(L / h + 1e-9) + 1)
    return np.concatenate([x, x]), np.concatenate([h * np.exp(x / 2), h * np.exp(-x / 2)])


def form(q, uc, diag=0.0):
    ip, dp = t55.atoms(W, L, *pole_atoms(q)); im, dm = t55.atoms(W, L, *uc)
    return t55.lowner(NU, W, ip - im, dp - dm) + diag * L * np.eye(len(W))


def s_seq(q, a, n):
    s = [2, a]
    for _ in range(n - 1):
        s.append(a * s[-1] - q * s[-2])
    return s


def closed_points(q, a, nmax):
    s = s_seq(q, a, nmax); N = [None] + [q ** n + 1 - s[n] for n in range(1, nmax + 1)]
    out = {}
    for d in range(1, nmax + 1):
        tot = sum(mobius(d // e) * N[e] for e in range(1, d + 1) if d % e == 0)
        out[d] = (tot // d, tot % d == 0)
    return out


def curve_form(q, a, exact=True):
    h = log(q); nmax = int(L / h + 1e-9)
    if exact:
        B = closed_points(q, a, nmax)
        return form(q, prime_atoms(q, {d: v[0] for d, v in B.items()}), 2 * h), all(v[1] and v[0] >= 0 for v in B.values())
    s = s_seq(q, a, nmax); x = h * np.arange(1, nmax + 1)
    im, dm = t55.atoms(W, L, x, np.array([h * s[n] * q ** (-n / 2) for n in range(1, nmax + 1)]))
    return t55.lowner(NU, W, im, dm) + 2 * h * L * np.eye(len(W)), True


def main():
    res = {"dimension": int(T.shape[0])}
    A = []
    for q in (2, 3, 5):
        nmax = int(L / log(q) + 1e-9); counts = {d: gauss(q, d) for d in range(1, nmax + 1)}; counts[1] += 1
        ev = t55.eig(L, form(q, prime_atoms(q, counts)))
        A.append({"q": q, "degrees": nmax, "max_abs_eigenvalue": float(np.abs(ev).max())}); print(A[-1], flush=True)
    B, g1 = [], True
    for p in (5, 7, 11, 13):
        seen = {}
        for a in range(p):
            for b in range(p):
                if (4 * a ** 3 + 27 * b * b) % p:
                    ap = p + 1 - count_fp(a, b, p); seen[ap] = seen.get(ap, 0) + 1
        for ap, n in sorted(seen.items()):
            G, ok = curve_form(p, ap); g1 &= ok; ev = t55.eig(L, G)
            B.append({"p": p, "a": ap, "curves": n, "lam_min": float(ev[0]), "lam_max": float(ev[-1]), "above_1e-6": int((ev > 1e-6).sum()),
                      "zeros_in_band": int(sum(1 for k in range(-200, 201) for sg in (1, -1) if abs((sg * acos(ap / (2 * sqrt(p))) + 2 * pi * k) / log(p)) <= 40))})
        print(p, [(x["a"], round(x["lam_min"], 12), x["above_1e-6"], x["zeros_in_band"]) for x in B if x["p"] == p], flush=True)
    G2 = []
    for p in (5, 7, 11, 13):
        avals = sorted(x["a"] for x in B if x["p"] == p)
        for ap in (avals[0], min(avals, key=abs), avals[-1]):
            h = log(p); th = acos(ap / (2 * sqrt(p))); k = np.arange(-int(1e5 * h / (2 * pi)), int(1e5 * h / (2 * pi)) + 1)
            diff = t55.eig(L, curve_form(p, ap)[0] - t55.zero_side(L, (th + 2 * pi * k) / h))
            G2.append({"p": p, "a": ap, "max_abs_difference": float(np.abs(diff).max())}); print(G2[-1], flush=True)
    C = []
    for p in (5, 7, 11, 13):
        a = floor(2 * sqrt(p)) + 1
        row = {"p": p, "a_integer": a, "lam_min_integer": float(t55.eig(L, curve_form(p, a)[0])[0]), "epsilon": {}}
        for e in (1e-2, 1e-4, 1e-6):
            row["epsilon"][str(e)] = float(t55.eig(L, curve_form(p, 2 * sqrt(p) * (1 + e), exact=False)[0])[0])
        row["at_bound"] = float(t55.eig(L, curve_form(p, 2 * sqrt(p), exact=False)[0])[0])
        C.append(row); print(row, flush=True)
    gates = {"G1": bool(g1), "G2": bool(max(x["max_abs_difference"] for x in G2) < 1e-4)}
    preds = {"P1": bool(all(x["max_abs_eigenvalue"] < 1e-8 for x in A)), "P2": bool(all(x["lam_min"] >= -1e-8 for x in B)),
             "P3": bool(all(x["lam_min_integer"] < -1e-3 for x in C)), "P4": bool(all(x["epsilon"]["0.0001"] < -1e-6 for x in C))}
    res.update({"A": A, "B": B, "G2": G2, "C": C, "curves_total": int(sum(x["curves"] for x in B)), "gates": gates, "predictions": preds})
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"curves_total": res["curves_total"], "gates": gates, "predictions": preds}))


if __name__ == "__main__":
    main()
