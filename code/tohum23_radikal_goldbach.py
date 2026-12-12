"""KS-23: radikalin Goldbach ortalaması; bkz. audit/ks23-protocol-2026-12-12.md."""
import hashlib
import json
import platform
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum14c_radikal_spektrum_kontrol import sieve_rad  # noqa: E402
from tohum18_acik_noktalar import GAM, grid  # noqa: E402

OUT = ROOT / "audit" / "ks23-results" / "results.json"
PROTOCOL = ROOT / "audit" / "ks23-protocol-2026-12-12.md"
KS18 = ROOT / "audit" / "ks18-results" / "results.json"
N = 10**7


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(), "numpy": np.__version__,
           "protocol_sha256": sha(PROTOCOL), "script_sha256": sha(Path(__file__)), "ks18_sha256": sha(KS18)}
    rad, primes = sieve_rad(N)
    pf = primes.astype(np.float64)
    C = float(np.exp(np.sum(np.log1p(-1 / (pf * (pf + 1))))))
    pred18 = json.loads(KS18.read_text(encoding="utf-8"))["A2_predictions_written_first"]
    PQ = []
    for p in pred18:
        w = 1 + complex(0.5, p["gamma"]) / 2
        PQ.append(p["P"] * 2 * C / abs((w + 1) * (w + 2)))
    res["PQ_written_first"] = PQ
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")

    ri64 = rad.astype(np.int64); ri64[0] = 0
    size = 1 << int(np.ceil(np.log2(2 * N + 2)))
    F = [np.fft.rfft(((ri64 >> (8 * i)) & 255).astype(np.float64), size) for i in range(3)]
    A = np.zeros(N + 1)
    for k in range(5):  # Değişiklik 1: 8 bitlik parçalar, her parça konvolüsyonu tam sayıya yuvarlanır
        S = sum(F[i] * F[k - i] for i in range(3) if 0 <= k - i < 3)
        A += np.rint(np.fft.irfft(S, size)[: N + 1]) * float(2 ** (8 * k))
    del F
    ri = rad[:2001].astype(np.int64); ri[0] = 0
    brute = np.array([int(np.dot(ri[1:n], ri[n - 1:0:-1])) for n in range(2, 2001)], dtype=np.float64)
    g1 = bool(np.all(np.abs(A[2:2001] - brute) <= 1e-6 * brute))
    Q = np.cumsum(A)
    m = 10**4
    ri2 = rad[: m + 1].astype(np.int64); ri2[0] = 0
    Rc = np.cumsum(ri2)
    qd = int(sum(int(ri2[a]) * int(Rc[m - a]) for a in range(1, m)))
    g2 = abs(Q[m] - qd) / qd < 1e-9
    res["gate"] = {"G1": g1, "G2": bool(g2), "G2_values": [float(Q[m]), qd], "passed": bool(g1 and g2)}
    if not (g1 and g2):
        OUT.write_text(json.dumps(res, indent=2), encoding="utf-8"); print(res["gate"]); return
    U, X = grid(1e3, N)
    Xf = X.astype(np.float64)
    y = (Q[X] - C**2 * Xf**4 / 24) / Xf**3.25
    e = np.exp(-U / 4)
    base = [np.ones_like(U), e, U * e]
    cols = list(base)
    for g in GAM:
        cols += [np.cos(g / 2 * U), np.sin(g / 2 * U)]
    co, *_ = np.linalg.lstsq(np.stack(cols, 1), y, rcond=None)
    M = [float(np.hypot(co[3 + 2 * k], co[4 + 2 * k])) for k in range(10)]
    ratio = [M[k] / PQ[k] for k in range(10)]
    r_with = y - np.stack(cols, 1) @ co
    cb, *_ = np.linalg.lstsq(np.stack(base, 1), y, rcond=None)
    r_wo = y - np.stack(base, 1) @ cb
    rkM, rkP = np.argsort(np.argsort(M[:6])), np.argsort(np.argsort(PQ[:6]))
    res.update({
        "C": C, "measured_M": M, "ratio": ratio,
        "P1": {"ratios_1_3": ratio[:3], "passed": all(0.9 <= v <= 1.1 for v in ratio[:3])},
        "P2": {"rank_matches": int((rkM == rkP).sum()), "passed": int((rkM == rkP).sum()) >= 5},
        "descriptive": {"resid_std_with_waves": float(np.std(r_with)), "resid_std_without": float(np.std(r_wo))},
    })
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("gate", "P1", "P2", "descriptive")}, indent=1))
    for k in range(10):
        print(k + 1, round(PQ[k], 6), round(M[k], 6), round(ratio[k], 3))


if __name__ == "__main__":
    main()
