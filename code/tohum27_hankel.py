"""KS-27: toplama lifinin Hankel matrisi; bkz. audit/ks27-protocol-2026-12-12.md."""
import hashlib
import json
import platform
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum18_acik_noktalar import primes_upto  # noqa: E402

OUT = ROOT / "audit" / "ks27-results" / "results.json"
PROTOCOL = ROOT / "audit" / "ks27-protocol-2026-12-12.md"
n = 4000


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def hankel(ind):
    i = np.arange(1, n + 1)
    return ind[i[:, None] + i[None, :]].astype(np.float64)


def rbar(ev):
    ev = np.sort(ev)
    s = np.diff(ev)
    s = s[s > 0]
    r = np.minimum(s[1:], s[:-1]) / np.maximum(s[1:], s[:-1])
    return float(r.mean())


def stat(M):
    ev = np.linalg.eigvalsh(M)
    pos = np.sort(ev[ev > 0])
    pos = pos[: int(len(pos) * 0.99)]
    lo, hi = int(len(pos) * 0.2), int(len(pos) * 0.8)
    return rbar(pos[lo:hi]), float(ev.max())


def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(), "numpy": np.__version__,
           "protocol_sha256": sha(PROTOCOL), "script_sha256": sha(Path(__file__))}
    ind = np.zeros(2 * n + 1, dtype=bool); ind[primes_upto(2 * n)] = True
    M = hankel(ind)
    i = np.arange(1, n + 1)
    cnt = int(ind[i[:, None] + i[None, :]].sum())
    g1 = bool(np.array_equal(M, M.T)) and int(M.sum()) == cnt
    G = np.random.default_rng(99).normal(size=(n, n)); G = (G + G.T) / 2
    goe = rbar(np.linalg.eigvalsh(G)[n // 5: 4 * n // 5])
    poi = rbar(np.sort(np.random.default_rng(99).uniform(0, 1, n)))
    g2 = 0.52 <= goe <= 0.54 and 0.37 <= poi <= 0.40
    res["gate"] = {"G1": g1, "G2": bool(g2), "goe": goe, "poisson": poi, "passed": bool(g1 and g2)}
    if not res["gate"]["passed"]:
        OUT.parent.mkdir(parents=True, exist_ok=True); OUT.write_text(json.dumps(res, indent=2)); print(res); return
    rp, lp = stat(M)
    ctrl, lmax = [], []
    m = np.arange(2 * n + 1)
    for seed in range(20):
        rng = np.random.default_rng(seed)
        p = np.where((m >= 3) & (m % 2 == 1), 2 / np.log(np.maximum(m, 3)), 0.0)
        c = rng.random(2 * n + 1) < p
        c[2] = True
        r, l = stat(hankel(c))
        ctrl.append(r); lmax.append(l)
    ctrl = np.array(ctrl)
    res.update({
        "prime_rbar": rp, "control_rbar": ctrl.tolist(),
        "P1": {"min": float(ctrl.min()), "max": float(ctrl.max()), "passed": bool(ctrl.min() <= rp <= ctrl.max())},
        "descriptive": {"control_mean": float(ctrl.mean()), "control_sd": float(ctrl.std(ddof=1)),
                        "z": float((rp - ctrl.mean()) / ctrl.std(ddof=1)),
                        "lambda_max_prime": lp, "lambda_max_control_mean": float(np.mean(lmax)),
                        "refs": {"poisson": 0.386, "goe": 0.531, "gue": 0.600}},
    })
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("gate", "prime_rbar", "P1", "descriptive")}, indent=1))


if __name__ == "__main__":
    main()
