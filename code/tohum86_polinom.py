"""KS-86: the table over a finite field (a demonstration of known theorems).

Protocol: audit/ks86-protocol-2026-12-15.md.
Run: python code/tohum86_polinom.py   ->   audit/ks86-results/results.json
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks86-results"
FIELDS = {2: 12, 3: 8, 5: 5}


def mobius(n):
    m, p = 1, 2
    while p * p <= n:
        if n % p == 0:
            n //= p
            if n % p == 0:
                return 0
            m = -m
        p += 1
    return -m if n > 1 else m


def gauss(p, n):
    return sum(mobius(d) * p ** (n // d) for d in range(1, n + 1) if n % d == 0) // n


def monic(p, d):
    """Monic polynomials of degree d as coefficient tuples, lowest degree first."""
    out = [()]
    for _ in range(d):
        out = [t + (c,) for t in out for c in range(p)]
    return [t + (1,) for t in out]


def mul(a, b, p):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return tuple(v % p for v in r)


def arm_a():
    rows = []
    for p, dmax in FIELDS.items():
        polys = {d: monic(p, d) for d in range(1, dmax + 1)}
        marked = {d: set() for d in polys}
        for i in range(1, dmax + 1):
            for j in range(i, dmax - i + 1):
                m = marked[i + j]
                for a in polys[i]:
                    for b in polys[j]:
                        m.add(mul(a, b, p))
        for d in range(1, dmax + 1):
            gaps = p ** d - len(marked[d])
            rows.append({"p": p, "degree": d, "monic": p ** d, "gaps": gaps, "gauss": gauss(p, d), "main_term": p ** d / d,
                         "correction_times_d_over_sqrt": (gaps * d - p ** d) / p ** (d / 2)})
            print(rows[-1], flush=True)
    return rows


def count_fp(a, b, p):
    sq = [0] * p
    for y in range(p):
        sq[y * y % p] += 1
    return 1 + sum(sq[(x * x * x + a * x + b) % p] for x in range(p))


def count_fp2(a, b, p):
    g = next(v for v in range(2, p) if pow(v, (p - 1) // 2, p) == p - 1)      # non-residue; elements u + v*sqrt(g)
    mulq = lambda s, t: ((s[0] * t[0] + g * s[1] * t[1]) % p, (s[0] * t[1] + s[1] * t[0]) % p)
    els = [(u, v) for u in range(p) for v in range(p)]
    sq = {}
    for y in els:
        s = mulq(y, y); sq[s] = sq.get(s, 0) + 1
    total = 1
    for x in els:
        x3 = mulq(mulq(x, x), x)
        total += sq.get(((x3[0] + a * x[0] + b) % p, (x3[1] + a * x[1]) % p), 0)
    return total


def arm_b():
    primes = [p for p in range(5, 98) if all(p % q for q in range(2, int(p ** 0.5) + 1))]
    rows, hasse, ext = [], True, True
    for p in primes:
        n, worst, checked = 0, 0.0, 0
        for a in range(p):
            for b in range(p):
                if (4 * a ** 3 + 27 * b * b) % p == 0:
                    continue
                ap = p + 1 - count_fp(a, b, p); n += 1
                worst = max(worst, abs(ap) / (2 * p ** 0.5))
                if p <= 13:
                    checked += 1
                    ext &= count_fp2(a, b, p) == p * p + 1 - (ap * ap - 2 * p)
        hasse &= worst <= 1
        rows.append({"p": p, "curves": n, "largest_abs_ap_over_2sqrtp": worst, "extension_checked": checked})
        print(rows[-1], flush=True)
    return rows, hasse, ext


def main():
    A = arm_a(); B, hasse, ext = arm_b()
    preds = {"P1": bool(all(r["gaps"] == r["gauss"] for r in A)), "P2": bool(hasse), "P3": bool(ext)}
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps({"A": A, "B": B, "predictions": preds}, indent=1) + "\n", encoding="utf-8", newline="\n")
    print(json.dumps(preds))


if __name__ == "__main__":
    main()
