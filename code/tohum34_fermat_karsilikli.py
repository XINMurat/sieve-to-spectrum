"""KS-34: karşılıklı Fermat bölümleri; bkz. audit/ks34-protocol-2026-12-13.md."""
import hashlib, json, platform, sys
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
from scipy import stats
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum18_acik_noktalar import primes_upto  # noqa: E402
OUT = ROOT / "audit" / "ks34-results" / "results.json"
PROT = ROOT / "audit" / "ks34-protocol-2026-12-13.md"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
q = lambda a, p: ((pow(a, p - 1, p * p) - 1) // p) % p

def leg(a, p):
    return 1 if pow(a, (p - 1) // 2, p) == 1 else -1

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "numpy": np.__version__, "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__))}
    P = [int(p) for p in primes_upto(3000) if p > 2]
    rng = np.random.default_rng(12345)
    g1 = True
    for _ in range(1000):
        p = int(rng.choice(P)); a, b = (int(x) for x in rng.integers(1, 10**6, 2))
        if a % p and b % p: g1 &= q(a * b, p) == (q(a, p) + q(b, p)) % p
    g2 = q(2, 1093) == 0
    res["gate"] = {"G1": bool(g1), "G2": bool(g2)}
    if not (g1 and g2):
        OUT.write_text(json.dumps(res, indent=2)); print(res); return
    X, Y, M1, Mm1, QR = [], [], [], [], []
    for i, p in enumerate(P):
        for l in P[i + 1:]:
            X.append(q(l, p) / p); Y.append(q(p, l) / l)
            M1.append(l % p == 1); Mm1.append(l % p == p - 1); QR.append(leg(l, p) * leg(p, l))
    X, Y, M1, Mm1, QR = map(np.array, (X, Y, M1, Mm1, QR))
    r = float(np.corrcoef(X, Y)[0, 1])
    sh = np.array([np.corrcoef(X, np.random.default_rng(s).permutation(Y))[0, 1] for s in range(200)])
    lo, hi = np.percentile(sh, [1, 99])
    H, _, _ = np.histogram2d(X, Y, bins=10, range=[[0, 1], [0, 1]])
    E = np.outer(H.sum(1), H.sum(0)) / H.sum()
    chi2 = float(((H - E) ** 2 / E).sum()); pv = float(stats.chi2.sf(chi2, 81))
    sub = lambda m: (float(np.corrcoef(X[m], Y[m])[0, 1]), int(m.sum()))
    res.update({"n_pairs": int(len(X)), "pearson": r, "shuffle_band": [float(lo), float(hi)],
                "P1": bool(lo <= r <= hi), "chi2": chi2, "chi2_p": pv, "P2": bool(pv > 0.01),
                "desc": {"spearman": float(stats.spearmanr(X, Y)[0]), "l_eq_1_mod_p": sub(M1), "l_eq_m1_mod_p": sub(Mm1),
                         "qr_plus": sub(QR == 1), "qr_minus": sub(QR == -1),
                         "X_zero": int((X == 0).sum()), "Y_zero": int((Y == 0).sum())}})
    OUT.write_text(json.dumps(res, indent=2), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("gate", "n_pairs", "pearson", "shuffle_band", "P1", "chi2", "chi2_p", "P2", "desc")}, indent=1))

if __name__ == "__main__":
    main()
