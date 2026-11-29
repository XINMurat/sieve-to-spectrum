"""KS-10 (scoped): the four ingredients of Stepanov's method; see audit/ks10-protocol-2026-11-29.md."""
import hashlib
import json
import platform
from datetime import datetime, timezone
from math import comb, isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks10-results" / "results.json"
PROTOCOL = ROOT / "audit" / "ks10-protocol-2026-11-29.md"
PS = (101, 211, 307)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


# polynomials as coefficient lists, low degree first
def trim(a):
    while a and a[-1] == 0:
        a.pop()
    return a


def mul(a, b, p=None):
    r = [0] * (len(a) + len(b) - 1) if a and b else []
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    if p:
        r = [c % p for c in r]
    return trim(r)


def deriv(a, p):
    return trim([(i * a[i]) % p for i in range(1, len(a))])


def ev(a, x, p):
    r = 0
    for c in reversed(a):
        r = (r * x + c) % p
    return r


def powpoly(a, e, p=None):
    r, b = [1], a[:]
    while e:
        if e & 1:
            r = mul(r, b, p)
        b = mul(b, b, p)
        e >>= 1
    return r


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n) + 1))


def count_points(a, b, p):
    sq = [0] * p
    for y in range(p):
        sq[y * y % p] += 1
    return 1 + sum(sq[(x * x * x + a * x + b) % p] for x in range(p))


def main():
    gate = {}
    lhs = powpoly([1, 1], 101, 101)
    gate["frobenius_mod_p"] = lhs == trim([1] + [0] * 100 + [1])
    gate["not_over_integers"] = powpoly([1, 1], 101) != [1] + [0] * 100 + [1]
    gate["known_count_E_1_1_mod_5"] = count_points(1, 1, 5) == 9  # amendment 1: was 5, a protocol error
    gate["passed"] = all(gate.values())

    records = []
    if gate["passed"]:
        ok1 = []
        for p in PS:
            for j in (1, 2, 3):
                xjp = [0] * (j * p) + [1]
                xjp1 = [0] * (j * p + 1) + [1]
                ok1.append(deriv(xjp, p) == [] and deriv(xjp1, p) != [])
        records.append(dict(name="derivative_kills_pth_powers", passed=all(ok1), cases=len(ok1)))
        ok2 = []
        for p in PS:
            c = (p - 1) // 2
            S = {x * x % p for x in range(1, p)}
            ok2.append(all(pow(x, c, p) == 1 and pow(x, p, p) == x for x in S))
            ok2.append(all(pow(x, c, p) == p - 1 for x in range(1, p) if x not in S))
        records.append(dict(name="coordinates_constant_on_S", passed=all(ok2), cases=len(ok2)))
        ok3 = []
        for p in PS:
            S = sorted({x * x % p for x in range(1, p)})
            base = [1]
            for s in S:
                base = mul(base, [(-s) % p, 1], p)
            for l in (1, 2, 3):
                G = powpoly(base, l, p)
                good = G != [] and len(G) - 1 == l * len(S)
                D = G
                for t in range(l):
                    good = good and all(ev(D, s, p) == 0 for s in S)
                    D = deriv(D, p)
                good = good and any(ev(D, s, p) != 0 for s in S)
                ok3.append(good)
        records.append(dict(name="multiplicity_bounds_count", passed=all(ok3), cases=len(ok3)))
        rows, ok4 = [], True
        for p in range(5, 201):
            if not is_prime(p):
                continue
            for a, b in ((1, 1), (-1, 0), (0, 1), (2, 3)):
                if (4 * a ** 3 + 27 * b ** 2) % p == 0:
                    continue
                N = count_points(a % p, b % p, p)
                good = (N - p - 1) ** 2 <= 4 * p
                ok4 = ok4 and good
                rows.append((p, a, b, N, good))
        records.append(dict(name="hasse_bound", passed=ok4, curves=len(rows),
                            max_ratio=max(abs(N - p - 1) / (2 * p ** 0.5) for p, a, b, N, g in rows)))
    result = dict(utc=datetime.now(timezone.utc).isoformat(), python=platform.python_version(),
                  protocol_sha256=sha(PROTOCOL), script_sha256=sha(Path(__file__)), instrument_gate=gate,
                  checks=records, not_run="full auxiliary-polynomial construction (Stepanov's bound itself)",
                  passed=bool(gate["passed"] and len(records) == 4 and all(r["passed"] for r in records)))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result))
    if not result["passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
