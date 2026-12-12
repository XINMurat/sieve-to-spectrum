"""KS-19: noktasal Goldbach sıfır sinyali yalnızca ψ mi? bkz. audit/ks19-protocol-2026-12-12.md."""
import hashlib
import json
import platform
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum18_acik_noktalar import GAM, mangoldt, near, pointwise_spec, primes_upto, sing_vec  # noqa: E402

OUT = ROOT / "audit" / "ks19-results" / "results.json"
PROTOCOL = ROOT / "audit" / "ks19-protocol-2026-12-12.md"
N = 4 * 10**6


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(), "numpy": np.__version__,
           "protocol_sha256": sha(PROTOCOL), "script_sha256": sha(Path(__file__))}
    L = mangoldt(N)
    size = 1 << int(np.ceil(np.log2(2 * N + 2)))
    R = np.fft.irfft(np.fft.rfft(L, size) ** 2, size)[: N + 1]
    n = np.arange(6, N + 1, 2)
    sg = sing_vec(n, primes_upto(N)[1:])
    r = R[n] - n * sg
    psi = np.cumsum(L)
    e = psi[n] - n
    pk0, pm0 = pointwise_spec(n, r)
    res["G1"] = {"peaks": pk0, "near": near(pk0, GAM), "peak_median": pm0,
                 "passed": near(pk0, GAM) == 3 and abs(pm0 - 4.88) / 4.88 < 0.01}
    if not res["G1"]["passed"]:
        OUT.parent.mkdir(parents=True, exist_ok=True); OUT.write_text(json.dumps(res, indent=2)); print(res); return
    m = n >= 1000
    st = 2 * sg / sg.mean()
    E = np.fft.rfft(e)
    rng = np.random.default_rng(0)
    ph = np.exp(2j * np.pi * rng.random(len(E))); ph[0] = 1
    es = np.fft.irfft(np.abs(E) * ph, len(e))

    def fit(x):
        c = float(np.dot(r[m], x[m]) / np.dot(x[m], x[m]))
        y = r - c * x
        pk, pm = pointwise_spec(n, y)
        return {"c": c, "var_explained": float(1 - np.var(y[m]) / np.var(r[m])), "peaks": pk,
                "near": near(pk, GAM), "peak_median": pm}
    u, md, ct = fit(e), fit(st * e), fit(es)
    res |= {
        "V_uniform": u, "V_mod": md, "control": ct,
        "P1": {"c": u["c"], "passed": 3 <= u["c"] <= 5},
        "P2": {"near": u["near"], "verdict": "passed" if u["near"] <= 1 else ("refuted" if u["near"] >= 3 else "undecided")},
        "P3": {"near": ct["near"], "passed": ct["near"] >= 3},
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
