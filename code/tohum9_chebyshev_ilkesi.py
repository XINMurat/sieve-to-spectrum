"""KS-09: Chebyshev's principle (divisibility against size); see audit/ks09-protocol-2026-11-29.md."""
import hashlib
import json
import platform
from datetime import datetime, timezone
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks09-results" / "results.json"
PROTOCOL = ROOT / "audit" / "ks09-protocol-2026-11-29.md"
NMAX = 2000
BIG = (10**4, 5 * 10**4, 10**5)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def primes_upto(m):
    s = bytearray([1]) * (m + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, int(m**0.5) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return [i for i in range(m + 1) if s[i]]


def v_binom(n, p):
    """Legendre: v_p(C(2n, n))."""
    v, q = 0, p
    while q <= 2 * n:
        v += (2 * n) // q - 2 * (n // q)
        q *= p
    return v


def v_direct(x, p):
    v = 0
    while x % p == 0:
        x //= p
        v += 1
    return v


def main():
    P = primes_upto(2 * max(BIG))
    gate = {}
    gate["known_252"] = comb(10, 5) == 252 and [p for p in P if 5 < p <= 10] == [7] and 252 % 7 == 0
    gate["legendre_matches_direct"] = all(v_binom(n, p) == v_direct(comb(2 * n, n), p)
                                          for n in range(1, 61) for p in P if p <= 2 * n)
    misses = [(n, p) for n in range(3, NMAX + 1) for p in P if 2 * n / 3 < p <= n and v_binom(n, p) != 0]
    gate["control_A_nondivisibility_detected"] = not misses and any(2 * n / 3 < p <= n for n in range(3, NMAX + 1) for p in P[:50])
    fail_B = None
    prod = 1
    for n in range(1, NMAX + 1):
        pr = 1
        for p in P:
            if p > 2 * n:
                break
            if p > n:
                pr *= p
        if not pr < 2**n:
            fail_B = n
            break
    gate["control_B_false_bound_fails"] = fail_B is not None
    gate["control_B_first_failure_n"] = fail_B
    gate["passed"] = all(v for k, v in gate.items() if k != "control_B_first_failure_n")

    records = []
    if gate["passed"]:
        def check(n):
            ps = [p for p in P if n < p <= 2 * n]
            div = all(v_binom(n, p) >= 1 for p in ps)
            pr = 1
            for p in ps:
                pr *= p
            c = comb(2 * n, n)
            return div, pr < 4**n and pr <= c, len(ps)
        bad_div, bad_size = [], []
        for n in range(1, NMAX + 1):
            d, s, _ = check(n)
            if not d:
                bad_div.append(n)
            if not s:
                bad_size.append(n)
        records.append(dict(name="divisibility_n_le_2000", passed=not bad_div, failures=bad_div[:10]))
        records.append(dict(name="size_n_le_2000", passed=not bad_size, failures=bad_size[:10]))
        for n in BIG:
            d, s, k = check(n)
            records.append(dict(name=f"big_{n}", passed=d and s, primes_in_interval=k, divisibility=d, size=s))
    result = dict(utc=datetime.now(timezone.utc).isoformat(), python=platform.python_version(),
                  protocol_sha256=sha(PROTOCOL), script_sha256=sha(Path(__file__)), instrument_gate=gate,
                  checks=records, passed=bool(gate["passed"] and len(records) == 5 and all(r["passed"] for r in records)))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result))
    if not result["passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
