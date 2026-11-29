"""KS-12: Seed 3's characters next to the proof's auxiliary primes; see audit/ks12-protocol-2026-11-29.md."""
import hashlib
import json
import platform
from datetime import datetime, timezone
from math import gcd, isqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks12-results" / "results.json"
PROTOCOL = ROOT / "audit" / "ks12-protocol-2026-11-29.md"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def sieve(m):
    s = bytearray([1]) * (m + 1)
    s[0:2] = b"\x00\x00"
    for i in range(2, isqrt(m) + 1):
        if s[i]:
            s[i * i::i] = bytearray(len(s[i * i::i]))
    return s


def jacobi(a, n):
    a %= n
    r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            r = -r
        a %= n
    return r if n == 1 else 0


def euler(p, d):
    v = pow(p, (d - 1) // 2, d)
    return 1 if v == 1 else (-1 if v == d - 1 else 0)


def mobius_upto(m):
    mu = [1] * (m + 1)
    mu[0] = 0
    is_p = sieve(m)
    for p in range(2, m + 1):
        if is_p[p]:
            for k in range(p, m + 1, p):
                mu[k] = -mu[k]
            for k in range(p * p, m + 1, p * p):
                mu[k] = 0
    return mu


def mobius_slow(n):
    r, d, k = 1, 2, n
    while d * d <= k:
        if k % d == 0:
            k //= d
            if k % d == 0:
                return 0
            r = -r
        d += 1
    return -r if k > 1 else r


def prim_root(p):
    fac, m, d = set(), p - 1, 2
    while d * d <= m:
        while m % d == 0:
            fac.add(d)
            m //= d
        d += 1
    if m > 1:
        fac.add(m)
    return next(g for g in range(2, p) if all(pow(g, (p - 1) // f, p) != 1 for f in fac))


def characters(q, d):
    """All characters of (Z/qd)^x for distinct odd primes q, d, as dicts n -> value index (a, b) with exponents."""
    gq, gd = prim_root(q), prim_root(d)
    lq = {pow(gq, i, q): i for i in range(q - 1)}
    ld = {pow(gd, i, d): i for i in range(d - 1)}
    return gq, gd, lq, ld


def main():
    is_p = sieve(10 ** 7)
    gate = {}
    gate["euler_matches_jacobi"] = all(euler(p, d) == jacobi(p, d) for d in range(3, 2000) if is_p[d] for p in range(1, d))
    mu = mobius_upto(10 ** 5)
    gate["mobius_matches"] = all(mu[n] == mobius_slow(n) for n in range(1, 2001))
    gq, gd, lq, ld = characters(3, 7)
    gate["character_count_3_7"] = (3 - 1) * (7 - 1) == 12 and len(lq) == 2 and len(ld) == 6
    gate["passed"] = all(gate.values())

    records = []
    if gate["passed"]:
        pairs = [(q, d) for d in range(7, 3001) if is_p[d] and d % 16 == 7 for q in range(3, d) if is_p[q] and q % 8 == 3 and (d + 1) % q == 0]
        records.append(dict(name="A2_pairs_exist", passed=len(pairs) > 0, pairs=len(pairs), first=pairs[:5]))
        okA1, rows = True, []
        for q, d in pairs:
            gq, gd, lq, ld = characters(q, d)
            H = [n for n in range(1, q * d) if gcd(n, q * d) == 1 and jacobi(n, q) == 1 and jacobi(n, d) == 1]
            trivial = []
            # character (a, b): n -> exp(2 pi i (a*lq[n%q]/(q-1) + b*ld[n%d]/(d-1)))
            for a in range(q - 1):
                for b in range(d - 1):
                    if all((a * lq[n % q] * (d - 1) + b * ld[n % d] * (q - 1)) % ((q - 1) * (d - 1)) == 0 for n in H):
                        trivial.append((a, b))
            # parity: value at -1
            par = {}
            for a, b in trivial:
                e = (a * lq[(q - 1)] * (d - 1) + b * ld[(d - 1)] * (q - 1)) % ((q - 1) * (d - 1))
                par[(a, b)] = "even" if e == 0 else "odd"
            expected = {(0, 0): "even", ((q - 1) // 2, 0): "odd", (0, (d - 1) // 2): "odd", ((q - 1) // 2, (d - 1) // 2): "even"}
            good = len(trivial) == 4 and par == expected
            okA1 = okA1 and good
            rows.append(dict(q=q, d=d, trivial=len(trivial), ok=good))
        records.append(dict(name="A1_four_characters_and_parities", passed=okA1 and len(pairs) > 0, pairs_checked=len(rows)))
        desc = []
        X = 10 ** 5
        for q, d in pairs[:3]:
            Mq = sum(mu[n] * jacobi(n, q) for n in range(1, X + 1))
            Md = sum(mu[n] * jacobi(n, d) for n in range(1, X + 1))
            Mqd = sum(mu[n] * jacobi(n, q) * jacobi(n, d) for n in range(1, X + 1))
            M0 = sum(mu[n] for n in range(1, X + 1) if gcd(n, q * d) == 1)
            desc.append(dict(q=q, d=d, M_q=Mq, M_d=Md, M_qd=Mqd, M_principal=M0, sqrtX=round(X ** 0.5, 1)))
        def B(q0, cls):
            ds = [d for d in range(cls, 10 ** 7, q0) if is_p[d]]
            bad = [d for d in ds if not (d % 8 == 7 and all(euler(p, d) == 1 for p in (2, 3, 5, 7, 11)))]
            return ds, bad
        ds1, bad1 = B(18480, 9239)
        records.append(dict(name="B1_q0_18480", passed=len(ds1) > 0 and not bad1, primes=len(ds1), failures=bad1[:5]))
        ds2, bad2 = B(36960, 18479)
        records.append(dict(name="B2_q0_36960", passed=len(ds2) > 0 and not bad2, primes=len(ds2), failures=bad2[:5]))
        ds0, bad0 = B(18480, 9241)
        records.append(dict(name="B0_control_neighbour_class_fails", passed=len(bad0) > 0, primes=len(ds0), failing=len(bad0)))
    else:
        desc = []
    result = dict(utc=datetime.now(timezone.utc).isoformat(), python=platform.python_version(),
                  protocol_sha256=sha(PROTOCOL), script_sha256=sha(Path(__file__)), instrument_gate=gate,
                  checks=records, descriptive_mobius=desc,
                  passed=bool(gate["passed"] and len(records) == 5 and all(r["passed"] for r in records)))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result))
    if not result["passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
