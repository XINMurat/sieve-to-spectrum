"""KS-33: küçük asallar gerçek, büyükler sahte; bkz. audit/ks33-protocol-2026-12-12.md."""
import hashlib, json, platform, sys
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum18_acik_noktalar import primes_upto  # noqa: E402
from tohum29_dirichlet_kesit import stat  # noqa: E402
from tohum31_beurling import matrix  # noqa: E402
OUT = ROOT / "audit" / "ks33-results" / "results.json"
PROT = ROOT / "audit" / "ks33-protocol-2026-12-12.md"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    sys.setrecursionlimit(10000)
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "numpy": np.__version__, "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__))}
    pr = primes_upto(20011).astype(float)
    Gr, _ = matrix(list(pr[pr <= 20000])); rr, lr, _, dr = stat(Gr)
    evr = np.sort(np.linalg.eigvalsh(Gr))
    res["real"] = {"rbar": rr, "degenerate": dr, "lmax": lr, "gate": bool(abs(rr - 0.5034560246344355) < 1e-6 and dr == 1469)}
    for p0 in (63, 13):
        vals, degs, lms, nps, dev = [], [], [], [], []
        for s in range(20):
            rng = np.random.default_rng(s)
            q = pr.copy()
            for i in range(1, len(pr) - 1):
                if pr[i] > p0:
                    q[i] = rng.uniform(pr[i] - (pr[i] - pr[i - 1]) / 2, pr[i] + (pr[i + 1] - pr[i]) / 2)
            q = np.sort(q[pr <= 20000])
            G, npp = matrix(list(q))
            r, l, _, d = stat(G); vals.append(r); degs.append(d); lms.append(l); nps.append(npp)
            dev.append(float(np.mean(np.abs(np.sort(np.linalg.eigvalsh(G)) - evr))))
            print(p0, s, round(r, 4), d, npp, flush=True)
        v = np.array(vals); z = float((rr - v.mean()) / v.std(ddof=1)); p1 = bool(v.min() <= rr <= v.max())
        gate = res["real"]["gate"] and all(545 <= x <= 555 for x in nps)
        res[f"p0_{p0}"] = {"gate": bool(gate), "P1": p1, "signal": bool((not p1) and abs(z) >= 3),
                           "rbar": vals, "degenerate": degs, "lmax": lms, "pseudo_primes": nps, "spec_dev": dev,
                           "desc": {"mean": float(v.mean()), "sd": float(v.std(ddof=1)), "range": [float(v.min()), float(v.max())],
                                    "z": z, "deg_mean": float(np.mean(degs)), "spec_dev_mean": float(np.mean(dev))}}
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")
    for p0 in (63, 13):
        r = res[f"p0_{p0}"]; print(p0, {k: r[k] for k in ("gate", "P1", "signal", "desc")}, "npp", min(r["pseudo_primes"]), max(r["pseudo_primes"]))

if __name__ == "__main__":
    main()
