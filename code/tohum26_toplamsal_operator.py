"""KS-26: Λ'nın toplamsal konvolüsyon operatörü; bkz. audit/ks26-protocol-2026-12-12.md."""
import hashlib
import json
import platform
import sys
from datetime import datetime, timezone
from fractions import Fraction
from math import gcd
from pathlib import Path

import numpy as np
from sympy import mobius, totient

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum18_acik_noktalar import mangoldt  # noqa: E402

OUT = ROOT / "audit" / "ks26-results" / "results.json"
PROTOCOL = ROOT / "audit" / "ks26-protocol-2026-12-12.md"
N = 2**24
FRACS = sorted({Fraction(a, q) for q in range(1, 31) for a in range(q) if gcd(a, q) == 1})


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def nearest(x):
    best = min(FRACS + [Fraction(1)], key=lambda f: abs(x - f))
    return best


def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(), "numpy": np.__version__,
           "protocol_sha256": sha(PROTOCOL), "script_sha256": sha(Path(__file__))}
    L = mangoldt(N - 1)
    S = np.conj(np.fft.fft(L))  # Σ Λ(n) e(+nk/N)
    psi = float(L.sum())
    rng = np.random.default_rng(0)
    n = np.arange(N)
    g2 = all(abs(S[k] - np.sum(L * np.exp(2j * np.pi * n * k / N))) <= 1e-6 * abs(S[k])
             for k in rng.integers(1, N, 20))
    g1 = abs(S[0].real - psi) / psi < 1e-9
    res["gate"] = {"G1": bool(g1), "G2": bool(g2), "passed": bool(g1 and g2)}
    if not (g1 and g2):
        OUT.parent.mkdir(parents=True, exist_ok=True); OUT.write_text(json.dumps(res, indent=2)); print(res); return
    A = np.abs(S)
    top = np.argsort(-A)[:20]
    rows, inside, ok = [], 0, True
    for k in top:
        x = Fraction(int(k), N)
        f = nearest(x)
        q = f.denominator if f != 1 else 1
        d = float(x - f)
        within = abs(d) <= 1 / N and q <= 30
        D = N if d == 0 else abs(np.sin(np.pi * N * d) / np.sin(np.pi * d))
        mu, ph = int(mobius(q)), int(totient(q))
        P = abs(mu) / ph * D
        ratio = float(A[k] / P) if P > 0 else None
        if within:
            inside += 1
            ok &= ratio is not None and 0.95 <= ratio <= 1.05
        rows.append({"k": int(k), "a_q": f"{f.numerator}/{q}", "q": q, "delta_N": d * N, "absS": float(A[k]),
                     "P": float(P), "ratio": ratio, "within": bool(within), "arg": float(np.angle(S[k]))})
    # majör yay enerji payı
    maj = np.zeros(N, dtype=bool)
    for f in FRACS:
        c = int(round(float(f) * N)) % N
        maj[(c - 1) % N] = maj[c] = maj[(c + 1) % N] = True
    share = float((A[maj] ** 2).sum() / (A**2).sum())
    res.update({"top20": rows, "P1": {"inside": inside, "passed": inside >= 17}, "P2": {"passed": bool(ok)},
                "descriptive": {"major_arc_energy_share": share, "major_bins": int(maj.sum())}})
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("gate", "P1", "P2", "descriptive")}, indent=1))
    for r in rows:
        print(r["a_q"], round(r["delta_N"], 3), round(r["ratio"], 4) if r["ratio"] else None, r["within"])


if __name__ == "__main__":
    main()
