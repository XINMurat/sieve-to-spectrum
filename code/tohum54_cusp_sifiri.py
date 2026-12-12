"""KS-54: Re s = 1/2 doğrusunda cusp formu sıfırı; bkz. audit/ks54-protocol-2026-12-13.md."""
import hashlib, json, platform, sys
from datetime import datetime, timezone
from pathlib import Path
import mpmath as mp
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum53_gauss_operator import L  # noqa: E402
OUT = ROOT / "audit" / "ks54-results" / "results.json"
PROT = ROOT / "audit" / "ks54-protocol-2026-12-13.md"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
det = lambda s, M: abs(complex(np.linalg.det(np.eye(M) - L(s, M) @ L(s, M))))

def main():
    mp.mp.dps = 20
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__))}
    a, b = det(0.5 + 9.5j, 32), det(0.5 + 9.5j, 40)
    res.update({"gate_M32": a, "gate_M40": b, "G": bool(abs(a - b) / b < 0.01)})
    print(res, flush=True)
    ts = np.round(np.arange(5, 12.0001, 0.01), 4)
    v = np.array([det(0.5 + 1j * t, 32) for t in ts]); med = float(np.median(v))
    mins = sorted((i for i in range(1, len(ts) - 1) if v[i] < v[i - 1] and v[i] < v[i + 1]), key=lambda i: v[i])
    lm = [{"t": float(ts[i]), "absdet": float(v[i]), "rel": float(v[i] / med)} for i in mins]
    C1 = bool(lm and abs(lm[0]["t"] - 9.5337) <= 0.02 and lm[0]["rel"] < 0.01)
    at = {str(g): float(v[np.argmin(abs(ts - g))] / med) for g in (7.0673, 10.5110)}
    C2 = all(r >= 0.2 for r in at.values()) and not any(abs(m["t"] - g) <= 0.05 for m in lm for g in (7.0673, 10.5110))
    res.update({"median": med, "local_minima": lm, "riemann_rel": at, "C1": C1, "C2": bool(C2),
                "scan": {"t": ts.tolist(), "absdet": v.tolist()}})
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(res, indent=1), encoding="utf-8")
    print({k: res[k] for k in ("median", "riemann_rel", "C1", "C2")}, lm[:5])

if __name__ == "__main__":
    main()
