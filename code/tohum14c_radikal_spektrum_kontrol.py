"""KS-14c: KS-14a'nın düzgün kontrollü ve genişletilmiş tekrarı; bkz. audit/ks14c-protocol-2026-12-11.md."""
import hashlib
import json
import platform
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks14c-results" / "results.json"
PROTOCOL = ROOT / "audit" / "ks14c-protocol-2026-12-11.md"
NBIG, NSMALL = 10**8, 10**7
TARGETS = [14.134725 / 2, 21.022040 / 2, 25.010858 / 2, 30.424876 / 2, 32.935062 / 2, 37.586178 / 2,
           40.918719 / 2, 43.327073 / 2, 48.005151 / 2, 49.773832 / 2]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rad_trial(n):
    r, p = 1, 2
    while p * p <= n:
        if n % p == 0:
            r *= p
            while n % p == 0:
                n //= p
        p += 1
    return r * (n if n > 1 else 1)


def sieve_rad(m):
    s = np.ones(m + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(m**0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    primes = np.nonzero(s)[0]
    del s
    rad = np.ones(m + 1, dtype=np.int32)
    for p in primes:
        rad[p::p] *= p
    return rad, primes


def grid(lo, hi):
    U = np.linspace(np.log(lo), np.log(hi), 2**14)
    return U, np.floor(np.exp(U)).astype(np.int64)


def S_at(vals, X):
    """Σ_{n≤x} vals[n] (vals[0] dışarıda), parça parça int64."""
    out = np.empty(len(X), dtype=np.int64)
    run, start, k = 0, 1, 0
    step = 10**7
    while k < len(X):
        end = min(start + step, len(vals))
        cs = np.cumsum(vals[start:end], dtype=np.int64) + run
        while k < len(X) and X[k] < end:
            out[k] = cs[X[k] - start]
            k += 1
        run = int(cs[-1])
        start = end
    return out


def spectrum(U, y):
    e = np.exp(-U / 4)
    A = np.stack([np.ones_like(U), e, U * e], axis=1)
    y = y - A @ np.linalg.lstsq(A, y, rcond=None)[0]
    F = np.abs(np.fft.rfft(y * np.hanning(len(y)), 2**18))
    om = 2 * np.pi * np.fft.rfftfreq(2**18, U[1] - U[0])
    m = (om >= 2) & (om <= 20)
    om, F = om[m], F[m]
    pk = [i for i in range(1, len(F) - 1) if F[i] > F[i - 1] and F[i] >= F[i + 1]]
    pk.sort(key=lambda i: -F[i])
    return [float(om[i]) for i in pk[:5]]


def T(peaks):
    return sum(1 for w in peaks if min(abs(w - t) for t in TARGETS) <= 0.15)


def main():
    rad, primes = sieve_rad(NBIG)
    rng2 = np.random.default_rng(2)
    g1 = all(int(rad[n]) == rad_trial(n) for n in range(1, 10_001)) and \
        all(int(rad[n]) == rad_trial(int(n)) for n in rng2.integers(1, NBIG + 1, 1000))
    pf = primes.astype(np.float64)
    C = float(np.exp(np.sum(np.log1p(-1 / (pf * (pf + 1))))))
    del primes, pf

    def y_of(vals, lo, hi):
        U, X = grid(lo, hi)
        return U, (S_at(vals, X) - C * X.astype(np.float64) ** 2 / 2) / X**1.25

    U7, y7 = y_of(rad, 1e3, NSMALL)
    pk7 = spectrum(U7, y7)
    g2 = abs(pk7[0] - 7.077) <= 0.01
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(), "numpy": np.__version__,
           "protocol_sha256": sha(PROTOCOL), "script_sha256": sha(Path(__file__)), "C": C,
           "instrument_gate": {"G1": g1, "G2_reproduces_ks14a": g2, "peaks_1e7": pk7, "passed": g1 and g2}}
    if res["instrument_gate"]["passed"]:
        U8, y8 = y_of(rad, 1e3, NBIG)
        pk8 = spectrum(U8, y8)
        T8, T7 = T(pk8), T(pk7)
        n = np.arange(NSMALL + 1, dtype=np.float64)
        g = rad[: NSMALL + 1].astype(np.float64) / np.maximum(n, 1)
        rng = np.random.default_rng(1)
        Ts = []
        for _ in range(200):
            gp = g[1:].copy()
            rng.shuffle(gp)
            f = np.concatenate([[0.0], n[1:] * gp])
            U, X = grid(1e3, NSMALL)
            Sx = np.cumsum(f)[X]
            Ts.append(T(spectrum(U, (Sx - C * X.astype(np.float64) ** 2 / 2) / X**1.25)))
        Ts = np.array(Ts)
        share = float((Ts >= T7).mean())
        res |= {"checks": [
            {"name": "P1_T_ge_4_on_1e8", "T": T8, "peaks": pk8, "passed": T8 >= 4},
            {"name": "P2_null_share_le_1pct", "T_obs_1e7": T7, "share": share, "passed": share <= 0.01},
        ], "descriptive": {"null_T_counts": {int(k): int((Ts == k).sum()) for k in range(6)}}}
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
