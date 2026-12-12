"""KS-21: φ toplamında sıfır dalgaları (Riesz-2); bkz. audit/ks21-protocol-2026-12-12.md."""
import hashlib
import json
import platform
import sys
from datetime import datetime, timezone
from fractions import Fraction
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum18_acik_noktalar import GAM, grid, primes_upto  # noqa: E402

OUT = ROOT / "audit" / "ks21-results" / "results.json"
PROTOCOL = ROOT / "audit" / "ks21-protocol-2026-12-12.md"
N = 2 * 10**7
K6 = 6 / np.pi**2
res = {}


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def save():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")


def smooth(m):
    s1 = Fraction(m * (m + 1), 2)
    s2 = Fraction(m * (m + 1) * (2 * m + 1), 6)
    s3 = s1 * s1
    return float(s1 - 2 * s2 / m + s3 / (m * m))


def fit(U, y, freqs):
    cols = [np.ones_like(U), np.exp(-U / 2), np.exp(-U)]
    for f in freqs:
        cols += [np.cos(f * U), np.sin(f * U)]
    co = np.linalg.lstsq(np.stack(cols, 1), y, rcond=None)[0]
    return [float(np.hypot(co[3 + 2 * k], co[4 + 2 * k])) for k in range(len(freqs))], \
           [float(np.arctan2(co[4 + 2 * k], co[3 + 2 * k])) for k in range(len(freqs))]


def main():
    res.update({"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
                "numpy": np.__version__, "mpmath": mp.__version__,
                "protocol_sha256": sha(PROTOCOL), "script_sha256": sha(Path(__file__))})
    mp.mp.dps = 30
    pred = []
    for g in GAM:
        rho = mp.mpc(0.5, g)
        v = 2 * mp.zeta(rho - 1) / (mp.zeta(rho, derivative=1) * rho * (rho + 1) * (rho + 2))
        pred.append({"gamma": g, "P": float(2 * abs(v)), "phase": float(mp.arg(v))})
    res["predictions_written_first"] = pred
    save()

    phi = np.arange(N + 1, dtype=np.int64)
    for p in primes_upto(N):
        phi[p::p] -= phi[p::p] // p
    rng = np.random.default_rng(0)
    g1 = all(int(phi[n]) == sympy.totient(n) for n in range(1, 10_001)) and \
        all(int(phi[n]) == sympy.totient(int(n)) for n in rng.integers(1, N + 1, 200))
    n = np.arange(N + 1, dtype=np.float64)
    a = phi.astype(np.float64) - K6 * n
    a[0] = 0.0
    B0, B1, B2 = np.cumsum(a), np.cumsum(n * a), np.cumsum(n * n * a)

    def S2(m):
        return K6 * smooth(m) + B0[m] - 2 * B1[m] / m + B2[m] / (m * m)
    m0 = 10**4
    direct = sum(int(phi[k]) * (1 - k / m0) ** 2 for k in range(1, m0 + 1))
    g2 = abs(S2(m0) - direct) / direct < 1e-6
    res["instrument_gate"] = {"G1": bool(g1), "G2": bool(g2), "G2_values": [S2(m0), direct], "passed": bool(g1 and g2)}
    save()
    if not (g1 and g2):
        print(res["instrument_gate"]); return

    U, X = grid(1e3, N)
    Xf = X.astype(np.float64)
    E2 = np.array([S2(int(m)) for m in X]) - Xf**2 / (2 * np.pi**2) - 1 / 6
    M, ph = fit(U, E2 / np.sqrt(Xf), GAM)
    P = [p["P"] for p in pred]
    ratio = [M[k] / P[k] for k in range(10)]
    E0 = np.cumsum(phi.astype(np.float64))[X] - 3 * Xf**2 / np.pi**2
    M0, _ = fit(U, E0 / np.sqrt(Xf), GAM)
    rankM, rankP = np.argsort(np.argsort(M[:6])), np.argsort(np.argsort(P[:6]))
    res.update({
        "measured_M": M, "measured_phase": ph, "ratio_M_over_P": ratio,
        "P1": {"ratios_1_3": ratio[:3], "passed": all(0.8 <= r <= 1.25 for r in ratio[:3])},
        "P2": {"rank_matches": int((rankM == rankP).sum()), "passed": int((rankM == rankP).sum()) >= 5},
        "descriptive": {"sharp_sum_M": M0, "resid_std_E2": float(np.std(E2 / np.sqrt(Xf)))},
    })
    save()
    print(json.dumps({k: res[k] for k in ("instrument_gate", "P1", "P2")}, indent=1))
    for k in range(10):
        print(k + 1, round(P[k], 5), round(M[k], 5), round(ratio[k], 3), "| sharp", round(M0[k], 3))


if __name__ == "__main__":
    main()
