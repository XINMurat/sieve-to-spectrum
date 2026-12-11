"""KS-13: abc kalitesi çarpım tablosu lifinde; bkz. audit/ks13-protocol-2026-12-11.md."""
import hashlib
import json
import platform
from datetime import datetime, timezone
from math import gcd, log
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks13-results" / "results.json"
PROTOCOL = ROOT / "audit" / "ks13-protocol-2026-12-11.md"
N = 10_000


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rad_sieve(m):
    """Çarpım tablosu eleği: her asal p, katlarının radikaline bir kez çarpan olarak girer."""
    rad = np.ones(m + 1, dtype=np.int64)
    seen = np.zeros(m + 1, dtype=bool)
    for p in range(2, m + 1):
        if not seen[p]:  # p asal: daha küçük hiçbir asalın katı değil
            seen[p::p] = True
            rad[p::p] *= p
    return rad


def rad_trial(n):
    r, p = 1, 2
    while p * p <= n:
        if n % p == 0:
            r *= p
            while n % p == 0:
                n //= p
        p += 1
    return r * (n if n > 1 else 1)


def main():
    rad = rad_sieve(N)
    g1 = all(int(rad[n]) == rad_trial(n) for n in range(1, N + 1))

    a0, b0, c0 = 2, 3**10 * 109, 23**5
    big = rad_sieve(c0)
    r0 = int(big[a0]) * int(big[b0]) * int(big[c0])
    q0 = log(c0) / log(r0)
    g2 = a0 + b0 == c0 and gcd(a0, b0) == 1 and r0 == 15042 and abs(q0 - 1.6299) < 1e-4
    gate = {"G1_sieve_equals_trial_division": g1, "G2_known_triple": g2, "known_triple_q": q0, "passed": g1 and g2}
    result = {
        "utc": datetime.now(timezone.utc).isoformat(),
        "python": platform.python_version(),
        "numpy": np.__version__,
        "protocol_sha256": sha(PROTOCOL),
        "script_sha256": sha(Path(__file__)),
        "instrument_gate": gate,
    }
    if not gate["passed"]:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(result, indent=2), encoding="utf-8")
        print("GATE FAILED")
        return

    small = rad / np.arange(N + 1).clip(1) <= 0.1  # rad(x)/x <= 1/10
    rows = []
    worst_qprime = 0.0
    for c in range(3, N + 1):
        for a in range(1, (c + 1) // 2):
            b = c - a
            if gcd(a, b) != 1:
                continue
            r = int(rad[a]) * int(rad[b]) * int(rad[c])
            q = log(c) / log(r)
            worst_qprime = max(worst_qprime, log(c) / log(a * b * c))
            if q > 1.2:
                rows.append((q, a, b, c, int(small[a]) + int(small[b]) + int(small[c])))
    total = sum(1 for c in range(3, N + 1) for a in range(1, (c + 1) // 2) if gcd(a, c - a) == 1)

    def share(th):
        s = [r for r in rows if r[0] > th]
        return len(s), (sum(1 for r in s if r[4] >= 2) / len(s)) if s else None

    n12, p1 = share(1.2)
    n14, p14 = share(1.4)
    qa = [log(2 ** (k + 1)) / log(2) for k in range(1, 13)]  # rad(2^k·2^k·2^(k+1)) = 2
    checks = [
        {"name": "P1_share_q_gt_1.2", "triples": n12, "share": p1,
         "passed": None if p1 is None else p1 >= 0.9, "void": p1 is None},
        {"name": "A_no_gcd_unbounded", "q_by_k": qa,
         "passed": all(x < y for x, y in zip(qa, qa[1:])) and qa[-1] > 5},
        {"name": "B_n_instead_of_rad_below_1", "max_q_prime": worst_qprime, "passed": worst_qprime < 1},
    ]
    top = sorted(rows, reverse=True)[:5]
    result |= {
        "N": N,
        "checks": checks,
        "descriptive": {
            "coprime_triples": total,
            "count_q_gt_1.2": n12,
            "count_q_gt_1.4": n14,
            "P1_rule_share_at_q_gt_1.4": p14,
            "top5": [{"q": t[0], "a": t[1], "b": t[2], "c": t[3], "small_rad_count": t[4]} for t in top],
            "q_gt_1.2_by_small_rad_count": {k: sum(1 for r in rows if r[4] == k) for k in range(4)},
        },
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
