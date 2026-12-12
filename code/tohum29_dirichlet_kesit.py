"""KS-29: Λ Dirichlet konvolüsyonunun simetrik sonlu kesiti; bkz. audit/ks29-protocol-2026-12-12.md."""
import hashlib, json, platform, sys
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum18_acik_noktalar import mangoldt  # noqa: E402
OUT = ROOT / "audit" / "ks29-results" / "results.json"
PROT = ROOT / "audit" / "ks29-protocol-2026-12-12.md"
n = 4000
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

def build(w):
    D = np.zeros((n, n))
    for i in range(1, n + 1):
        for k in range(1, n // i + 1):
            D[i - 1, i * k - 1] = w[k]
    return D

def rbar(ev):
    s = np.diff(np.sort(ev)); s = s[s > 1e-12]
    r = np.minimum(s[1:], s[:-1]) / np.maximum(s[1:], s[:-1])
    return float(r.mean())

def stat(G):
    ev = np.linalg.eigvalsh(G)
    nz = np.sort(ev[np.abs(ev) > 1e-9]); c = len(nz) // 100
    nz = nz[c:len(nz) - c]; lo, hi = int(len(nz) * .2), int(len(nz) * .8)
    deg = int((np.diff(np.sort(ev)) <= 1e-12).sum())
    return rbar(nz[lo:hi]), float(ev.max()), int((np.abs(ev) <= 1e-9).sum()), deg

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "numpy": np.__version__, "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__))}
    L = mangoldt(n)
    D = build(L); G = (D + D.T) / 2
    nnz = sum(n // m for m in range(1, n + 1) if L[m] > 0)
    gate = np.array_equal(G, G.T) and np.allclose(D[0, :], L[1:n + 1]) and int((D != 0).sum()) == nnz
    res["gate"] = bool(gate)
    if not gate:
        OUT.write_text(json.dumps(res, indent=2)); print(res); return
    rp, lp, z0, dg = stat(G)
    ctrl, lm = [], []
    m = np.arange(n + 1)
    for s in range(20):
        rng = np.random.default_rng(s)
        w = np.where((m >= 2) & (rng.random(n + 1) < 1 / np.log(np.maximum(m, 2))), np.log(np.maximum(m, 2)), 0.0)
        Dc = build(w); r, l, _, _ = stat((Dc + Dc.T) / 2); ctrl.append(r); lm.append(l)
    c = np.array(ctrl)
    res.update({"prime_rbar": rp, "controls": ctrl, "P1": rp < 0.50,
                "P2": bool(c.min() <= rp <= c.max()),
                "desc": {"ctrl_mean": float(c.mean()), "ctrl_sd": float(c.std(ddof=1)),
                         "z": float((rp - c.mean()) / c.std(ddof=1)), "zero_eigs": z0, "degenerate": dg,
                         "lmax_prime": lp, "lmax_ctrl_mean": float(np.mean(lm)), "ctrl_range": [float(c.min()), float(c.max())]}})
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("gate", "prime_rbar", "P1", "P2", "desc")}, indent=1))

if __name__ == "__main__":
    main()
