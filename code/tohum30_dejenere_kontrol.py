"""KS-30: KS-29 için dejenerelik eşlenmiş kontrol; bkz. audit/ks30-protocol-2026-12-12.md."""
import hashlib, json, platform, sys
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum18_acik_noktalar import mangoldt  # noqa: E402
from tohum29_dirichlet_kesit import build, stat, n  # noqa: E402
OUT = ROOT / "audit" / "ks30-results" / "results.json"
PROT = ROOT / "audit" / "ks30-protocol-2026-12-12.md"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "numpy": np.__version__, "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__))}
    D = build(mangoldt(n)); rp, _, _, dp = stat((D + D.T) / 2)
    ctrl, degs = [], []
    for s in range(20):
        rng = np.random.default_rng(s)
        m = np.arange(n + 1)
        P = np.where((m >= 2) & (rng.random(n + 1) < 1 / np.log(np.maximum(m, 2))))[0]
        w = np.zeros(n + 1)
        for p in P:  # artan sırada: küçük taban kazanır
            q = p
            while q <= n:
                if w[q] == 0: w[q] = np.log(p)
                q *= p
        Dc = build(w); r, _, _, dg = stat((Dc + Dc.T) / 2); ctrl.append(r); degs.append(dg)
    c = np.array(ctrl)
    res.update({"prime_rbar": rp, "prime_degenerate": dp, "controls": ctrl, "control_degenerate": degs,
                "P1": bool(c.min() <= rp <= c.max()),
                "desc": {"mean": float(c.mean()), "sd": float(c.std(ddof=1)), "range": [float(c.min()), float(c.max())],
                         "z": float((rp - c.mean()) / c.std(ddof=1)), "deg_mean": float(np.mean(degs))}})
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("prime_rbar", "prime_degenerate", "P1", "desc")}, indent=1))

if __name__ == "__main__":
    main()
