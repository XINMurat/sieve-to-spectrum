"""KS-56: Weil formunda yerlerin payı; bkz. audit/ks56-protocol-2026-12-13.md."""
import hashlib, json, platform, sys
from datetime import datetime, timezone
from math import log
from pathlib import Path
import numpy as np
import scipy.linalg as sl
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
from tohum55_weil_formu import LMAX, TAU, XMAX, arch, atoms, freqs, lowner, pole, weights  # noqa: E402
OUT = ROOT / "audit" / "ks56-results" / "results.json"
PROT = ROOT / "audit" / "ks56-protocol-2026-12-13.md"
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
L = LMAX

def kappa_fn(M, nu, w):
    """u -> tr(M . lowner(sin(w u), 2 (L - u) cos(w u))): +-u'daki birim atom çiftinin M üzerindeki izi."""
    sign = np.where(np.round(nu[:, None] - nu[None, :]).astype(int) % 2 == 0, 1.0, -1.0)
    dw = w[:, None] - w[None, :]; np.fill_diagonal(dw, 1.0)
    C = 2 * sign / dw; np.fill_diagonal(C, 0.0)
    a = (M * C).sum(axis=0); d = np.diag(M).copy()
    def kap(u):
        u = np.atleast_1d(np.asarray(u, float)); out = np.empty(len(u))
        for i in range(0, len(u), 4096):
            ph = np.outer(u[i:i + 4096], w)
            out[i:i + 4096] = 2 * np.sin(ph) @ a + 2 * (L - u[i:i + 4096]) * (np.cos(ph) @ d)
        return out
    return kap

def main():
    res = {"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
           "numpy": np.__version__, "protocol_sha256": sha(PROT), "script_sha256": sha(Path(__file__)), "L": L}
    OUT.parent.mkdir(exist_ok=True)
    sv = np.ones(XMAX + 1, bool); sv[:2] = False
    for i in range(2, int(XMAX ** 0.5) + 1):
        if sv[i]: sv[i * i::i] = False
    primes = np.flatnonzero(sv)
    nu, w, T = freqs(L)
    Gp, Ga, Gm = lowner(nu, w, *pole(w, L)), lowner(nu, w, *arch(w, L)), lowner(nu, w, *atoms(w, L, *weights(primes)))
    B = L * T @ T.T
    lam, V = sl.eigh(T @ (Gp + Ga - Gm) @ T.T, B)
    isS = lam > TAU; res["dim"] = len(lam); res["dim_S"] = int(isS.sum()); res["lam_S"] = lam[isS].tolist()
    out = {}
    for name, sel in (("S", isS), ("N", ~isS)):
        Vs = T.T @ V[:, sel]; M = Vs @ Vs.T; kap = kappa_fn(M, nu, w)
        if name == "S":
            g2 = []
            for p in (2, 10007):
                k = np.arange(1, int(L / log(p) + 1e-9) + 1); c = log(p) * p ** (-k / 2)
                direct = float((M * lowner(nu, w, *atoms(w, L, k * log(p), c))).sum())
                g2.append(abs(direct - float(c @ kap(k * log(p)))))
            res["G2_err"] = g2; res["G2"] = bool(max(g2) < 1e-9)
            kapS = kap
        cp = np.zeros(len(primes)); base = primes.astype(float); cur = base.copy(); idx = np.arange(len(primes))
        while len(base):
            cp[idx] -= np.log(base) / cur ** 0.5 * kap(np.log(cur))
            keep = cur * base <= XMAX; base, idx = base[keep], idx[keep]; cur = cur[keep] * base
        out[name] = {"pole": float((M * Gp).sum()), "inf": float((M * Ga).sum()), "primes": float(cp.sum()),
                     "sum_lam": float(lam[sel].sum()), "dim": int(sel.sum()), "cp": cp}
    S, N = out["S"], out["N"]
    tot = S["pole"] + S["inf"] + S["primes"]
    res["G1_err"] = abs(tot - S["sum_lam"]) / S["sum_lam"]; res["G1"] = bool(res["G1_err"] < 1e-8)
    print({k: res[k] for k in ("dim", "dim_S", "G1_err", "G1", "G2_err", "G2")}, flush=True)
    if not (res["G1"] and res["G2"]):
        OUT.write_text(json.dumps(res, indent=1), encoding="utf-8"); sys.exit("gate failed; nothing read")
    cp = S["cp"]; top = np.argsort(-cp)[:10]
    res["S"] = {k: S[k] for k in ("pole", "inf", "primes", "sum_lam", "dim")}
    res["S"]["frac"] = {k: S[k] / S["sum_lam"] for k in ("pole", "inf", "primes")}
    res["S"]["top_primes"] = [[int(primes[i]), float(cp[i])] for i in top]
    res["S"]["cp_first_25"] = [[int(primes[i]), float(cp[i])] for i in range(25)]
    cum = np.cumsum(cp) / S["sum_lam"]
    res["S"]["cum_frac_at"] = {str(x): float(cum[np.searchsorted(primes, x, "right") - 1]) for x in (10, 100, 1000, 10 ** 4, 10 ** 5, 10 ** 6)}
    res["K1"] = bool(0.65 <= res["S"]["frac"]["primes"] <= 0.95)
    res["K2"] = bool(abs(res["S"]["frac"]["pole"]) <= 0.05)
    res["K3"] = bool(S["inf"] > 0 and S["inf"] > cp.max())
    n = np.arange(2, 101); ell = -np.log(n) / n ** 0.5 * kapS(np.log(n))
    isp = sv[n]; ispp = np.array([any(round(m ** (1 / k)) ** k == m and sv[round(m ** (1 / k))] for k in range(2, 7)) for m in n])
    a, b = ell[isp], ell[~isp & ~ispp]
    z = float((a.mean() - b.mean()) / np.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b)))
    res["K4_detail"] = {"n_primes": len(a), "n_comp": len(b), "mean_primes": float(a.mean()), "mean_comp": float(b.mean()),
                        "sd_primes": float(a.std(ddof=1)), "sd_comp": float(b.std(ddof=1)), "z": z,
                        "primes_positive": int((a > 0).sum()), "ell": ell.tolist()}
    res["K4"] = bool(z >= 3)
    mN = {k: N[k] / N["dim"] for k in ("pole", "inf", "primes")}; res["N_mean"] = mN; res["N_dim"] = N["dim"]
    res["K5"] = bool(0.5 <= mN["inf"] <= 1.0 and mN["primes"] < 0 and abs(sum(mN.values())) < 1e-6)
    OUT.write_text(json.dumps(res, indent=1), encoding="utf-8")
    d = dict(res); d["K4_detail"] = {k: v for k, v in res["K4_detail"].items() if k != "ell"}; d.pop("lam_S")
    print(json.dumps(d, indent=1)); print("lam_S:", np.round(lam[isS], 4).tolist())

if __name__ == "__main__":
    main()
