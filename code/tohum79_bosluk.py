"""KS-79: gaps of a sequence as its step approaches 1.

Protocol: audit/ks79-protocol-2026-12-15.md. No instrument; elementary arithmetic.
Run: python code/tohum79_bosluk.py   ->   audit/ks79-results/results.json
"""
import json
from fractions import Fraction
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks79-results"
NE, NT = 2000, 10 ** 4
QS = (1, 2, 3, 4, 5, 10, 100, 1000)
EPS = (0.3, 0.1, 0.03, 0.01)
ETAS = [s * v for v in (1e-5, 3e-5, 1e-4, 3e-4, 1e-3, 3e-3, 1e-2, 3e-2, 1e-1) for s in (1, -1)]
start = {"F1": lambda d: 2, "F2": lambda d: 2 * d}

lpf = np.zeros(NT + 1, int)
for i in range(2, NT + 1):
    if lpf[i] == 0:
        lpf[i::i] = np.where(lpf[i::i] == 0, i, lpf[i::i])
is_prime = lpf == np.arange(NT + 1)
is_prime[:2] = False
PAIRS = [(M, np.arange(M, NT // M + 1)) for M in range(2, int(NT ** 0.5) + 1)]


def exact_gaps(fam, d):
    a = Fraction(start[fam](d)); xs = []
    while a <= NE:
        xs.append(a); a += d
    S, prod = set(xs), set()
    for i, u in enumerate(xs):
        if u * u > NE:
            break
        for v in xs[i:]:
            p = u * v
            if p > NE:
                break
            prod.add(p)
    return len(xs), len(S - prod)


def covered(fam, eta, eps):
    d = 1 + eta; a = start[fam](d)
    K = int(np.floor((NT - a) / d + 1e-12)) + 1
    x = a + d * np.arange(K); cov = np.zeros(K, bool)
    for m in range(K):
        if x[m] * x[m] > NT + eps:
            break
        P = x[m] * x[m:]; P = P[P <= NT + eps]
        k = np.rint((P - a) / d).astype(int)
        ok = (k >= 0) & (k < K); k, P = k[ok], P[ok]
        cov[k[np.abs(P - (a + d * k)) <= eps]] = True
    return cov


def rule_miss(fam, eta):
    d = 1 + eta; miss = np.full(NT + 1, np.inf)
    for M, Ns in PAIRS:
        c = M * Ns
        v = np.abs(eta * (d * (M - 2) * (Ns - 2) - 2)) if fam == "F1" else np.abs(eta * d * c)
        miss[c] = np.minimum(miss[c], v)
    return miss


def main():
    res = {"NE": NE, "NT": NT}
    E = []
    for fam in ("F1", "F2"):
        for q in (0,) + QS:
            d = Fraction(1) if q == 0 else Fraction(q + 1, q)
            n, g = exact_gaps(fam, d)
            E.append({"family": fam, "q": q, "elements": n, "gaps": g, "share": g / n})
            print("E", E[-1], flush=True)
    res["E"] = E
    Trows = []
    for fam in ("F1", "F2"):
        for eps in EPS:
            for eta in [0.0] + ETAS:
                cov = covered(fam, eta, eps); K = len(cov)
                c = np.arange(2, min(K + 2, NT + 1)); cv = cov[:len(c)]
                pr, comp = is_prime[c], ~is_prime[c]
                even, odd = comp & (c % 2 == 0), comp & (c % 2 == 1)
                miss = rule_miss(fam, eta)[c]
                gapc = c[comp & ~cv]
                row = {"family": fam, "eps": eps, "eta": eta, "elements": int(K), "gaps": int((~cov).sum()),
                       "prime_partners": int(pr.sum()), "prime_gaps": int((pr & ~cv).sum()),
                       "even_comp": int(even.sum()), "even_gaps": int((even & ~cv).sum()),
                       "odd_comp": int(odd.sum()), "odd_gaps": int((odd & ~cv).sum()),
                       "rule_agreement": float(((miss[comp] <= eps) == cv[comp]).mean()),
                       "first_composite_gap": int(gapc[0]) if len(gapc) else None,
                       "by_lpf": {str(p): [int((odd & (lpf[c] == p)).sum()), int((odd & (lpf[c] == p) & ~cv).sum())] for p in (3, 5)}
                       | {"7+": [int((odd & (lpf[c] >= 7)).sum()), int((odd & (lpf[c] >= 7) & ~cv).sum())]}}
                if eps == 0.01:
                    row["gap_partners_to_300"] = [int(v) for v in c[(c <= 300) & ~cv]]
                Trows.append(row)
                print(f"T {fam} eps {eps:<5} eta {eta:+.0e} gaps {row['gaps']:>5} primes {row['prime_gaps']}/{row['prime_partners']} "
                      f"even {row['even_gaps']}/{row['even_comp']} odd {row['odd_gaps']}/{row['odd_comp']} rule {row['rule_agreement']:.3f} "
                      f"first {row['first_composite_gap']}", flush=True)
    res["T"] = Trows
    e = lambda fam, q: next(r for r in E if r["family"] == fam and r["q"] == q)
    t = lambda fam, eps, eta: next(r for r in Trows if r["family"] == fam and r["eps"] == eps and r["eta"] == eta)
    gates = {"G1": bool(all(e(f, 0)["gaps"] == 303 for f in ("F1", "F2"))),
             "G2": bool(all(t(f, eps, 0.0)["gaps"] == 1229 for f in ("F1", "F2") for eps in EPS))}
    p3 = []
    for eta in ETAS:
        target = 0.01 / ((1 + eta) * abs(eta))
        if 10 <= target <= 5000:
            f = t("F2", 0.01, eta)["first_composite_gap"]
            p3.append(f is not None and 0.5 <= f / target <= 2)
    share = lambda r, key: r["by_lpf"][key][1] / r["by_lpf"][key][0]
    r6 = t("F1", 0.01, 1e-4)
    preds = {"P1": bool(all(e("F1", q)["gaps"] == e("F1", q)["elements"] and e("F2", q)["share"] >= q / (q + 1) - 0.02 for q in QS if q >= 2)),
             "P2": bool(all(t("F1", 0.01, eta)["rule_agreement"] >= 0.8 for eta in ETAS)),
             "P3": bool(all(p3)),
             "P4": bool(all(t("F1", 0.01, eta)["even_gaps"] == 0 for eta in ETAS if abs(eta) <= 3e-3)),
             "P5": bool(all(t(f, 0.01, eta)["prime_gaps"] >= 0.85 * t(f, 0.01, eta)["prime_partners"] for f in ("F1", "F2") for eta in ETAS)),
             "P6": bool(share(r6, "7+") > share(r6, "3"))}
    res.update({"gates": gates, "predictions": preds})
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps({"gates": gates, "predictions": preds}))


if __name__ == "__main__":
    main()
