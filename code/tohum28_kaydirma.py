"""KS-28: asal sinyalinin kaydırma operatörü (matrix pencil); bkz. audit/ks28-protocol-2026-12-12.md."""
import hashlib, json, platform, sys
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum18_acik_noktalar import mangoldt  # noqa: E402
OUT = ROOT / "audit" / "ks28-results" / "results.json"
PROT = ROOT / "audit" / "ks28-protocol-2026-12-12.md"
G = [14.134725, 21.022040, 25.010858, 30.424876, 32.935062]
X = 10**7; NS = 2048; M = 40
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

def pencil(y, du):
    N = len(y); L = N // 3
    Y = np.array([y[i:i + L + 1] for i in range(N - L)])
    _, _, Vh = np.linalg.svd(Y, full_matrices=False)
    V = Vh[:M].conj().T
    lam = np.linalg.eigvals(np.linalg.pinv(V[:-1]) @ V[1:])
    return np.angle(lam) / du, 0.5 + np.log(np.abs(lam)) / du

def match(g, b, t):
    m = g > 0
    i = np.argmin(np.abs(g[m] - t))
    return float(g[m][i]), float(b[m][i])

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "numpy": np.__version__, "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__))}
    u = np.linspace(np.log(100), np.log(X), NS); du = u[1] - u[0]
    rng = np.random.default_rng(0)
    syn = sum(-2 * np.real(np.exp(1j * g * u) / (0.5 + 1j * g)) for g in G) + rng.normal(0, 0.02, NS)
    gs, bs = pencil(syn, du)
    gate = [match(gs, bs, g) for g in G]
    ok = all(abs(a - g) <= 0.01 and abs(b - 0.5) <= 0.03 for (a, b), g in zip(gate, G))
    res["gate"] = {"matches": gate, "passed": bool(ok)}
    psi = np.cumsum(mangoldt(X))
    y = (psi[np.floor(np.exp(u)).astype(np.int64)] - np.exp(u)) * np.exp(-u / 2)
    g, b = pencil(y, du)
    m = [match(g, b, t) for t in G]
    inj = y + 2 * np.real(np.exp((0.1 + 35j) * u) / (0.6 + 35j))
    gi, bi = pencil(inj, du)
    mi = match(gi, bi, 35.0)
    p1 = all(abs(a - t) <= 0.02 for (a, _), t in zip(m, G))
    p2 = all(0.4 <= bb <= 0.6 for _, bb in m[:3])
    p3 = abs(mi[0] - 35) <= 0.05 and 0.55 <= mi[1] <= 0.65
    better = abs(mi[1] - 0.6) <= 0.03 and abs(m[0][1] - 0.5) < 0.024
    res.update({"real": m, "injected": mi, "P1": bool(p1), "P2": bool(p2), "P3": bool(p3),
                "better_than_KS20": bool(better),
                "all_modes": sorted([[float(a), float(bb)] for a, bb in zip(g, b) if 0 < a < 60])})
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("gate", "real", "injected", "P1", "P2", "P3", "better_than_KS20")}, indent=1))
    print("modes 0<g<60:", [(round(a, 2), round(bb, 3)) for a, bb in res["all_modes"]])

if __name__ == "__main__":
    main()
