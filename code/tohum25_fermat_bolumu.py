"""KS-25: Fermat bölümü eksik türev olarak, her seferde bir asal; bkz. audit/ks25-protocol-2026-12-12.md."""
import hashlib
import json
import platform
from datetime import datetime, timezone
from math import gcd
from pathlib import Path

from sympy import factorint

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks25-results" / "results.json"
PROTOCOL = ROOT / "audit" / "ks25-protocol-2026-12-12.md"
CMAX = 5000


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def delta(n, p):
    return (n - n**p) // p


def vp(x, p, cap=10**9):
    if x == 0:
        return cap
    v = 0
    while x % p == 0:
        x //= p; v += 1
    return v


def delta_mod(n, p, k):
    M = p ** (k + 1)
    return ((n - pow(n, p, M)) % M) // p  # δ_p(n) mod p^k


def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "protocol_sha256": sha(PROTOCOL), "script_sha256": sha(Path(__file__))}
    g1 = all(delta(a + b, p) == delta(a, p) + delta(b, p) + (a**p + b**p - (a + b) ** p) // p and
             delta(a * b, p) == a**p * delta(b, p) + b**p * delta(a, p) + p * delta(a, p) * delta(b, p)
             for p in (2, 3, 5, 7) for a in range(1, 61) for b in range(1, 61))
    g2 = all(vp(delta(n, p), p) == e - 1 for n in range(2, 5001) for p, e in factorint(n).items() if p <= 97)
    res["gate"] = {"G1": g1, "G2": g2, "passed": g1 and g2}
    if not (g1 and g2):
        OUT.parent.mkdir(parents=True, exist_ok=True); OUT.write_text(json.dumps(res, indent=2)); print(res); return
    odd_cases = odd_fail = even_cases = even_fail = multi = trip_pp = 0
    for c in range(3, CMAX + 1):
        fc = factorint(c)
        pp = [(p, k) for p, k in fc.items() if k >= 2]
        if not pp:
            continue
        for a in range(1, (c + 1) // 2):
            b = c - a
            if gcd(a, b) != 1:
                continue
            trip_pp += 1
            multi += len(pp) >= 2
            for p, k in pp:
                M = p**k
                W = (delta_mod(a, p, k) * b - a * delta_mod(b, p, k)) % M
                kap = min(vp(W, p, k), k - 1) / (k - 1)
                if p == 2:
                    even_cases += 1; even_fail += kap != 0
                else:
                    odd_cases += 1; odd_fail += kap != 1
    res.update({
        "P1": {"cases": odd_cases, "exceptions": odd_fail, "passed": odd_fail == 0},
        "P2": {"cases": even_cases, "exceptions": even_fail, "passed": even_fail == 0},
        "descriptive": {"triples_with_powerful_c": trip_pp, "share_two_or_more_powerful_primes": multi / trip_pp,
                        "ks15_median_kappa_arithmetic_derivative": 0.0},
    })
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
