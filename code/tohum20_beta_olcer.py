"""KS-20: genlik büyümesinden Re ρ; bkz. audit/ks20-protocol-2026-12-12.md."""
import hashlib
import json
import platform
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum14c_radikal_spektrum_kontrol import S_at, sieve_rad  # noqa: E402
from tohum18_acik_noktalar import GAM, grid  # noqa: E402

OUT = ROOT / "audit" / "ks20-results" / "results.json"
PROTOCOL = ROOT / "audit" / "ks20-protocol-2026-12-12.md"
FREQ = [g / 2 for g in GAM] + [8.65]


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def amps(U, y):
    e = np.exp(-U / 4)
    cols = [np.ones_like(U), e, U * e]
    for f in FREQ:
        cols += [np.cos(f * U), np.sin(f * U)]
    co = np.linalg.lstsq(np.stack(cols, 1), y, rcond=None)[0]
    return np.array([np.hypot(co[3 + 2 * k], co[4 + 2 * k]) for k in range(len(FREQ))])


def beta_hat(U, y, nw=4):
    edges = np.linspace(U[0], U[-1], nw + 1)
    M, cen = [], []
    for j in range(nw):
        m = (U >= edges[j]) & (U <= edges[j + 1])
        M.append(amps(U[m], y[m])); cen.append(U[m].mean())
    M, cen = np.array(M), np.array(cen)
    out = []
    for k in range(len(FREQ)):
        A = np.stack([np.ones(nw), cen], 1)
        co, rs, *_ = np.linalg.lstsq(A, np.log(M[:, k]), rcond=None)
        resid = np.log(M[:, k]) - A @ co
        se = float(np.sqrt(resid @ resid / (nw - 2) / np.sum((cen - cen.mean()) ** 2)))
        out.append({"beta": float(2 * co[1] + 0.5), "se_beta": 2 * se, "M": M[:, k].tolist()})
    return out, cen.tolist()


def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(), "numpy": np.__version__,
           "protocol_sha256": sha(PROTOCOL), "script_sha256": sha(Path(__file__))}
    rad, primes = sieve_rad(10**8)
    pf = primes.astype(np.float64)
    C = float(np.exp(np.sum(np.log1p(-1 / (pf * (pf + 1))))))
    del primes, pf
    U, X = grid(1e3, 1e8)
    Xf = X.astype(np.float64)
    E = S_at(rad, X) - C * Xf**2 / 2
    del rad
    y = E / Xf**1.25
    M1 = amps(U, y)[0]
    um = (U[0] + U[-1]) / 2
    a = M1 / np.exp(0.05 * um)
    yi = (E + a * Xf**1.3 * np.cos(8.65 * U + 0.7)) / Xf**1.25
    real, cen = beta_hat(U, y)
    inj, _ = beta_hat(U, yi)
    bi = inj[10]["beta"]
    b = [real[k]["beta"] for k in range(3)]
    res |= {
        "window_centres": cen, "real": real, "injected": inj,
        "P0": {"beta_inj": bi, "passed": 0.55 <= bi <= 0.65},
        "P1": {"beta_1_3": b, "passed": all(0.40 <= v <= 0.60 for v in b)},
        "P2": {"passed": all(abs(v - 0.5) < abs(bi - 0.5) + 0.05 for v in b)},
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("P0", "P1", "P2")}, indent=1))
    for k in range(11):
        print(k, round(real[k]["beta"], 3), round(real[k]["se_beta"], 3), "| inj", round(inj[k]["beta"], 3))


if __name__ == "__main__":
    main()
