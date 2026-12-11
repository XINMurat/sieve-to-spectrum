"""KS-14a: Σ rad(n) hata teriminin spektrumu; bkz. audit/ks14a-protocol-2026-12-11.md."""
import hashlib
import json
import platform
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks14a-results" / "results.json"
PROTOCOL = ROOT / "audit" / "ks14a-protocol-2026-12-11.md"
N = 10_000_000
GAMMA = [14.134725, 21.022040, 25.010858, 30.424876, 32.935062]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def primes_upto(m):
    s = np.ones(m + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(m**0.5) + 1):
        if s[i]:
            s[i * i::i] = False
    return np.nonzero(s)[0]


def rad_sieve(m, primes):
    """Çarpım tablosu eleği: her asal katlarının radikaline bir kez girer."""
    rad = np.ones(m + 1, dtype=np.int64)
    for p in primes:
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


U = np.linspace(np.log(1e3), np.log(1e7), 2**14)
X = np.floor(np.exp(U)).astype(np.int64)


def spectrum(y):
    e = np.exp(-U / 4)
    A = np.stack([np.ones_like(U), e, U * e], axis=1)
    y = y - A @ np.linalg.lstsq(A, y, rcond=None)[0]
    y = y * np.hanning(len(y))
    F = np.abs(np.fft.rfft(y, 2**18))
    om = 2 * np.pi * np.fft.rfftfreq(2**18, U[1] - U[0])
    m = (om >= 2) & (om <= 20)
    om, F = om[m], F[m]
    pk = [i for i in range(1, len(F) - 1) if F[i] > F[i - 1] and F[i] >= F[i + 1]]
    pk.sort(key=lambda i: -F[i])
    return [(float(om[i]), float(F[i] / F[pk[0]])) for i in pk[:5]]


def main():
    primes = primes_upto(N)
    rad = rad_sieve(N, primes)
    g1 = all(int(rad[n]) == rad_trial(n) for n in range(1, 10_001))
    syn = spectrum(np.cos(7.067 * U) + 3 * np.exp(-U / 4))
    g2 = abs(syn[0][0] - 7.067) <= 0.2
    pf = primes.astype(np.float64)
    C = float(np.exp(np.sum(np.log1p(-1 / (pf * (pf + 1))))))
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(), "numpy": np.__version__,
           "protocol_sha256": sha(PROTOCOL), "script_sha256": sha(Path(__file__)),
           "instrument_gate": {"G1": g1, "G2_synthetic_peak": syn[0][0], "passed": g1 and g2}, "C": C}
    if res["instrument_gate"]["passed"]:
        S = np.cumsum(rad)  # S[x] = Σ_{n≤x} rad(n), rad[0] = 1 düzeltilir
        S -= 1
        a1 = abs(S[N] / (C * N * N / 2) - 1)
        y = (S[X] - C * X.astype(np.float64) ** 2 / 2) / X ** 1.25
        main_peaks = spectrum(y)
        rng = np.random.default_rng(0)
        r2 = rad[1:].copy().reshape(-1, 1000)
        r2 = rng.permuted(r2, axis=1).reshape(-1)
        S2 = np.concatenate([[0], np.cumsum(r2)])
        y2 = (S2[X] - C * X.astype(np.float64) ** 2 / 2) / X ** 1.25
        ctrl = spectrum(y2)
        res |= {
            "checks": [
                {"name": "A1_asymptotic", "rel_err_at_1e7": float(a1), "passed": bool(a1 < 1e-3)},
                {"name": "A2_peak_at_gamma1_over_2", "peak": main_peaks[0][0], "passed": abs(main_peaks[0][0] - 7.067) <= 0.5},
                {"name": "A3_block_shuffle_control", "peak": ctrl[0][0], "passed_as_control": abs(ctrl[0][0] - 7.067) > 0.5},
            ],
            "descriptive": {"top5_peaks_main": main_peaks, "top5_peaks_control": ctrl,
                            "gamma_over_2": [g / 2 for g in GAMMA],
                            "E_over_x125_at_1e7": float(y[-1])},
        }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
