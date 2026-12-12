"""KS-32: yoğunluğu eşlenmiş Beurling tabloları; bkz. audit/ks32-protocol-2026-12-12.md."""
import hashlib, json, platform, sys
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum18_acik_noktalar import primes_upto  # noqa: E402
from tohum29_dirichlet_kesit import stat  # noqa: E402
from tohum31_beurling import matrix  # noqa: E402
OUT = ROOT / "audit" / "ks32-results" / "results.json"
PROT = ROOT / "audit" / "ks32-protocol-2026-12-12.md"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    sys.setrecursionlimit(10000)
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "numpy": np.__version__, "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__))}
    pr = primes_upto(20000).astype(float)
    Gr, _ = matrix(list(pr)); rr, lr, _, dr = stat(Gr)
    lo = np.concatenate([[1.0], pr[:-1]])  # Amendment 1: q_1 = 2 aşağıda sabitlenir
    vals, degs, lms, nps = [], [], [], []
    for s in range(20):
        q = np.random.default_rng(s).uniform(lo, pr); q[0] = 2.0
        G, npp = matrix(sorted(q.tolist()))
        r, l, _, d = stat(G); vals.append(r); degs.append(d); lms.append(l); nps.append(npp)
        print(s, round(r, 4), d, npp, flush=True)
    gate = abs(rr - 0.5034560246344355) < 1e-6 and dr == 1469 and all(545 <= x <= 555 for x in nps)
    v = np.array(vals); z = float((rr - v.mean()) / v.std(ddof=1)); p1 = bool(v.min() <= rr <= v.max())
    res.update({"gate": bool(gate), "real": {"rbar": rr, "degenerate": dr, "lmax": lr},
                "matched": {"rbar": vals, "degenerate": degs, "lmax": lms, "pseudo_primes": nps},
                "P1": p1, "signal": bool((not p1) and abs(z) >= 3),
                "desc": {"mean": float(v.mean()), "sd": float(v.std(ddof=1)), "range": [float(v.min()), float(v.max())],
                         "z": z, "deg_mean": float(np.mean(degs)), "lmax_mean": float(np.mean(lms))}})
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("gate", "P1", "signal", "desc")}, indent=1))

if __name__ == "__main__":
    main()
