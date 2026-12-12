"""KS-24: noktasal görünürlüğün ölçeği; bkz. audit/ks24-protocol-2026-12-12.md."""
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

OUT = ROOT / "audit" / "ks24-results" / "results.json"
PROTOCOL = ROOT / "audit" / "ks24-protocol-2026-12-12.md"
N = 4 * 10**7


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(), "numpy": np.__version__,
           "protocol_sha256": sha(PROTOCOL), "script_sha256": sha(Path(__file__))}
    L = mangoldt(N)
    size = 1 << int(np.ceil(np.log2(2 * N + 2)))
    R = np.fft.irfft(np.fft.rfft(L, size) ** 2, size)[: N + 1]
    psi = np.cumsum(L)
    del L
    odd = primes_upto(N)[1:]
    out = {}
    for M in (4 * 10**6, N):
        n = np.arange(6, M + 1, 2)
        r = R[n] - n * sing_vec(n, odd)
        pk, pm = pointwise_spec(n, r)
        out[M] = (n, r, pk, pm)
    n0, r0, pk0, pm0 = out[4 * 10**6]
    res["G1"] = {"peaks": pk0, "near": near(pk0, GAM), "peak_median": pm0,
                 "passed": near(pk0, GAM) == 3 and abs(pm0 - 4.88) / 4.88 < 0.01}
    n, r, pk, pm = out[N]
    e = psi[n] - n
    m = n >= 1000
    c = float(np.dot(r[m], e[m]) / np.dot(e[m], e[m]))
    pkc, pmc = pointwise_spec(n, r - c * e)
    hi = n >= N // 2
    res.update({
        "P1": {"peak_median": pm, "passed": pm >= 4.9},
        "P2": {"peaks": pk, "near": near(pk, GAM), "passed": near(pk, GAM) >= 3},
        "descriptive": {"std_r_over_sqrt_n_upper_half": float(np.std(r[hi] / np.sqrt(n[hi]))), "c_hat": c,
                        "after_subtracting": {"peaks": pkc, "near": near(pkc, GAM), "peak_median": pmc}},
    })
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
