"""KS-18: OK-01'in hesaplanabilir beş açık noktası; bkz. audit/ks18-protocol-2026-12-12.md."""
import hashlib
import json
import platform
import sys
from datetime import datetime, timezone
from math import gcd, log
from pathlib import Path

import mpmath as mp
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "code"))
OUT = ROOT / "audit" / "ks18-results" / "results.json"
PROTOCOL = ROOT / "audit" / "ks18-protocol-2026-12-12.md"
GAM = [14.134725, 21.022040, 25.010858, 30.424876, 32.935062, 37.586178, 40.918719, 43.327073, 48.005151, 49.773832]
C2 = 0.6601618158
res = {}


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def save():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")


def primes_upto(m):
    s = np.ones(m + 1, dtype=bool); s[:2] = False
    for i in range(2, int(m**0.5) + 1):
        if s[i]: s[i * i::i] = False
    return np.nonzero(s)[0]


def mangoldt(m):
    L = np.zeros(m + 1)
    for p in primes_upto(m):
        lp, pk = log(p), int(p)
        while pk <= m:
            L[pk] = lp; pk *= int(p)
    return L


def near(peaks, targets, tol=0.15):
    return sum(1 for w in peaks if min(abs(w - t) for t in targets) <= tol)


def top_peaks(om, F, lo, hi, k=5):
    m = (om >= lo) & (om <= hi); om, F = om[m], F[m]
    pk = [i for i in range(1, len(F) - 1) if F[i] > F[i - 1] and F[i] >= F[i + 1]]
    pk.sort(key=lambda i: -F[i])
    return [float(om[i]) for i in pk[:k]], float(F.max() / np.median(F))


def spec_log(U, y, lo, hi, trend):
    A = np.stack(trend, axis=1)
    y = y - A @ np.linalg.lstsq(A, y, rcond=None)[0]
    F = np.abs(np.fft.rfft(y * np.hanning(len(y)), 2**18))
    om = 2 * np.pi * np.fft.rfftfreq(2**18, U[1] - U[0])
    return top_peaks(om, F, lo, hi)


def grid(lo, hi):
    U = np.linspace(np.log(lo), np.log(hi), 2**14)
    return U, np.floor(np.exp(U)).astype(np.int64)


def std_trend(U):
    return [np.ones_like(U), U, np.exp(-U / 2)]


def pointwise_spec(n, resid):
    """tohum4 boru hattı: çift n, u'da 40000 noktaya ara değer, Hann, bant [8, 45]."""
    u = np.log(n.astype(float))
    ug = np.linspace(u[100], u[-1], 40000)
    rg = np.interp(ug, u, resid)
    rg = (rg - rg.mean()) * np.hanning(len(rg))
    F = np.abs(np.fft.rfft(rg))
    om = 2 * np.pi * np.fft.rfftfreq(len(rg), d=ug[1] - ug[0])
    return top_peaks(om, F, 8, 45)


def sing(n, odd_primes):
    f = 2 * C2
    for p in odd_primes:
        if p > n: break
        if n % p == 0: f *= (p - 1) / (p - 2)
    return f


def sing_vec(S, odd_primes):
    """Elek: her tek asal yalnızca katlarına dokunur (Σ N/p işlem)."""
    m = int(S.max())
    f = np.full(m + 1, 2 * C2)
    for p in odd_primes:
        if p > m: break
        f[p::p] *= (p - 1) / (p - 2)
    return f[S]


def H_p(p, s):
    x = p ** (-s)
    return 1 + p * x * x / ((1 - x) * (1 + p * x))


def gate():
    L = mangoldt(3000)
    R = np.fft.irfft(np.fft.rfft(L, 8192) ** 2, 8192)[:3001]
    brute = np.array([sum(L[a] * L[n - a] for a in range(1, n)) for n in range(3001)])
    g1 = bool(np.all(np.abs(R - brute) <= 1e-6 * np.maximum(brute, 1)))
    Lb = mangoldt(4 * 10**6)
    U, X = grid(1e3, 4e6)
    psi = np.cumsum(Lb)[X]
    pk, _ = spec_log(U, (psi - X) / np.sqrt(X), 10, 45, std_trend(U))
    g2 = near(pk, GAM) >= 4
    s = complex(1.3, 7)
    err = 0.0
    for p in primes_upto(50):
        Ep = 1 + p ** (1 - s) / (1 - p ** (-s))
        err = max(err, abs(Ep * (1 - p ** (1 - s)) / (1 - p ** (2 - 2 * s)) - H_p(p, s)))
    pr = primes_upto(10**6).astype(float)
    C = float(np.exp(np.sum(np.log(H_p(pr, 2.0)))) / (np.pi**2 / 6))
    g3 = err < 1e-12 and abs(C - 0.704442) < 1e-5
    return {"G1": g1, "G2": g2, "G2_peaks": pk, "G3_err": err, "G3_C": C, "passed": bool(g1 and g2 and g3)}


def a1():
    N = 4 * 10**6
    L = mangoldt(N)
    size = 1 << int(np.ceil(np.log2(2 * N + 2)))
    R = np.fft.irfft(np.fft.rfft(L, size) ** 2, size)[: N + 1]
    U, X = grid(1e3, N)
    cs = np.cumsum(R)
    Y = (cs[X] - X.astype(float) ** 2 / 2) / X**1.5
    pk_a, pm_a = spec_log(U, Y, 10, 45, std_trend(U))
    odd = primes_upto(N)[1:]
    n = np.arange(6, N + 1, 2)
    r = R[n] - n * sing_vec(n, odd)
    z = np.zeros(len(n))
    for g in GAM:
        rho = complex(0.5, g)
        z += -2 * 2 * np.real(np.exp(rho * np.log(n)) / rho)
    pk_r, pm_r = pointwise_spec(n, r)
    pk_z, pm_z = pointwise_spec(n, r + z)
    mult = None
    for m in (1, 2, 5, 10, 20, 50, 100):
        if near(pointwise_spec(n, r + m * z)[0], GAM) >= 3:
            mult = m; break
    return {
        "P1a": {"peaks": pk_a, "near": near(pk_a, GAM), "peak_median": pm_a, "passed": near(pk_a, GAM) >= 3},
        "P1b": {"peaks_remainder": pk_r, "near_remainder": near(pk_r, GAM), "peaks_injected": pk_z,
                "near_injected": near(pk_z, GAM), "passed": near(pk_z, GAM) <= 1},
        "descriptive": {"min_multiple_detected": mult, "std_r_over_sqrt_n": float(np.std(r / np.sqrt(n))),
                        "std_z_over_sqrt_n": float(np.std(z / np.sqrt(n))), "peak_median_remainder": pm_r},
    }, R


def a2():
    mp.mp.dps = 30
    pr = primes_upto(10**7).astype(float)
    pred = []
    for g in GAM:
        rho = mp.mpc(0.5, g)
        s0 = 1 + rho / 2
        sc = complex(s0)
        H = complex(np.exp(np.sum(np.log(H_p(pr, sc)))))
        val = mp.zeta(rho / 2) * mp.mpc(H) / (2 * mp.zeta(rho, derivative=1) * s0)
        pred.append({"gamma": g, "P": float(2 * abs(val)), "phase": float(mp.arg(val))})
    res["A2_predictions_written_first"] = pred
    save()
    from tohum14c_radikal_spektrum_kontrol import S_at, sieve_rad
    rad, primes = sieve_rad(10**8)
    pf = primes.astype(np.float64)
    C = float(np.exp(np.sum(np.log1p(-1 / (pf * (pf + 1))))))
    del primes, pf
    U, X = grid(1e3, 1e8)
    y = (S_at(rad, X) - C * X.astype(np.float64) ** 2 / 2) / X**1.25
    e = np.exp(-U / 4)
    cols = [np.ones_like(U), e, U * e]
    for g in GAM:
        cols += [np.cos(g / 2 * U), np.sin(g / 2 * U)]
    co = np.linalg.lstsq(np.stack(cols, 1), y, rcond=None)[0]
    M = [float(np.hypot(co[3 + 2 * k], co[4 + 2 * k])) for k in range(10)]
    Mph = [float(np.arctan2(-co[4 + 2 * k], co[3 + 2 * k])) for k in range(10)]
    P = [p["P"] for p in pred]
    ratios = [M[k] / P[k] for k in range(10)]
    # P2d: varyansı eşleştirilmiş kontrol
    n7 = 10**7
    nn = np.arange(n7 + 1, dtype=np.float64)
    gr = rad[: n7 + 1].astype(np.float64) / np.maximum(nn, 1)
    del rad
    rng = np.random.default_rng(1)
    U7, X7 = grid(1e3, n7)
    fit = (X7 >= 1e5)
    tgt = [g / 2 for g in GAM]
    worst = 0
    for _ in range(200):
        sh = gr[1:].copy(); rng.shuffle(sh)
        vals = np.concatenate([[0.0], sh * nn[1:]])
        cs = np.cumsum(vals)[X7]
        En = cs - C * X7.astype(float) ** 2 / 2
        b = np.polyfit(np.log(X7[fit]), np.log(np.abs(En[fit]) + 1), 1)[0]
        e7 = np.exp(-b * U7)
        pk, _ = spec_log(U7, En / X7.astype(float) ** b, 2, 20, [np.ones_like(U7), e7, U7 * e7])
        worst = max(worst, near(pk, tgt))
    return {
        "measured_M": M, "measured_phase": Mph, "predicted_P": P, "ratio_M_over_P": ratios,
        "P2a": {"passed": all(0.67 <= ratios[k] <= 1.5 for k in (0, 1, 2, 4, 5))},
        "P2b": {"passed": int(np.argmin(P[:6])) == 3},
        "P2c": {"passed": int(np.argmin(M[:6])) == 3},
        "P2d": {"max_near_in_200": worst, "passed": worst <= 3},
    }


def a3(Rlam):
    N = 20000
    sv = np.zeros(N + 1, dtype=bool); sv[primes_upto(N)] = True
    ind = sv.astype(float)
    G = np.rint(np.fft.irfft(np.fft.rfft(ind, 2 * N + 2) ** 2, 2 * N + 2)[: N + 1]).astype(int)
    odd = primes_upto(N)[1:]
    S = np.arange(1002, N + 1, 2)

    def hl_old(s):
        tt = np.linspace(2, s - 2, 400)
        return np.trapezoid(1 / (np.log(tt) * np.log(s - tt)), tt)

    def hl_new(s):
        tt = 2 * (s / 4) ** np.linspace(0, 1, 10000)
        return 2 * np.trapezoid(1 / (np.log(tt) * np.log(s - tt)), tt)

    sg = sing_vec(S, odd)
    old = np.array([hl_old(int(s)) for s in S]) * sg
    new = np.array([hl_new(int(s)) for s in S]) * sg
    q_old, q_new = G[S] / old, G[S] / new
    med_new = float(np.median(q_new))
    return {
        "median_old_400pt": float(np.median(q_old)), "median_new": med_new,
        "P3a": {"passed": 0.985 <= med_new <= 1.015},
        "P3b": {"share_explained": (med_new - 0.955) / (1 - 0.955), "passed": (med_new - 0.955) / (1 - 0.955) > 0.5},
        "descriptive": {"median_Lambda_weighted": float(np.median(Rlam[S] / (S * sg))),
                        "median_new_10000_20000": float(np.median(q_new[S > 10000])),
                        "pct_1_99_new": [float(v) for v in np.percentile(q_new, [1, 99])]},
    }


def a4():
    from tohum15_tablo_turevi import tables
    N = 10_000
    rad, d = tables(N)
    P = np.arange(N + 1) // np.maximum(rad, 1)
    Q, RH, KQ, KV = [], [], [], []
    for c in range(3, N + 1):
        a = np.arange(1, (c + 1) // 2); b = c - a
        k = np.gcd(a, b) == 1; a, b = a[k], b[k]
        delta = d[c] - d[a] - d[b]
        Wab = d[a] * b - a * d[b]
        den = np.abs(d[a]) + np.abs(d[b]) + abs(d[c])
        rho = np.where(den > 0, np.abs(delta) / np.maximum(den, 1), 0.0)
        q = np.log(c) / np.log((rad[a] * rad[b] * rad[c]).astype(np.float64))
        Q.append(q); RH.append(rho)
        if P[c] > 1:
            KQ.append(q); KV.append(np.log(np.gcd(np.abs(Wab), P[c])) / log(P[c]))
    Q, RH, KQ, KV = map(np.concatenate, (Q, RH, KQ, KV))
    hi, khi = Q > 1.2, KQ > 1.2
    i_ok = float(np.median(RH[hi])) > float(np.median(RH))
    ii_ok = float((KV[khi] < 1e-12).mean()) > float((KV < 1e-12).mean())
    bins = [(0, 0.6), (0.6, 0.8), (0.8, 1.0), (1.0, 1.2), (1.2, 9)]
    rows = []
    for lo, hi_ in bins:
        m = (Q > lo) & (Q <= hi_); mk = (KQ > lo) & (KQ <= hi_)
        rows.append({"q_bin": [lo, hi_], "n": int(m.sum()), "median_rho": float(np.median(RH[m])) if m.any() else None,
                     "n_kappa": int(mk.sum()), "share_kappa0": float((KV[mk] < 1e-12).mean()) if mk.any() else None})

    def spearman(x, y):
        rx = np.argsort(np.argsort(x)); ry = np.argsort(np.argsort(y))
        return float(np.corrcoef(rx, ry)[0, 1])
    return {
        "P4": {"i_median_rho_hi": float(np.median(RH[hi])), "median_rho_all": float(np.median(RH)),
               "ii_share_k0_hi": float((KV[khi] < 1e-12).mean()), "share_k0_all": float((KV < 1e-12).mean()),
               "supported": bool(i_ok and ii_ok), "prediction_not_supported_passed": not (i_ok and ii_ok)},
        "bins": rows, "spearman_q_rho": spearman(Q, RH), "spearman_q_kappa": spearman(KQ, KV),
    }


def a5():
    N = 2 * 10**7
    L = mangoldt(N + 30)
    U, X = grid(1e3, N)
    out = {}
    odd = primes_upto(100)[1:]
    for h in (2, 6, 30):
        cs = np.cumsum(L[: N + 1] * L[h: N + 1 + h])
        y = (cs[X] - sing(h, odd) * X) / np.sqrt(X)
        pk, pm = spec_log(U, y, 10, 45, std_trend(U))
        out[f"h{h}"] = {"peaks": pk, "near": near(pk, GAM), "peak_median": pm}
    psi = np.cumsum(L[: N + 1]); sq = np.cumsum(L[: N + 1] ** 2)
    A = ((psi[X] ** 2 - sq[X]) / 2 - X.astype(float) ** 2 / 2) / X**1.5
    pk, pm = spec_log(U, A, 10, 45, std_trend(U))
    return {"P5a": {**out, "passed": all(v["near"] <= 1 for v in out.values())},
            "P5b": {"peaks": pk, "near": near(pk, GAM), "peak_median": pm, "passed": near(pk, GAM) >= 3}}


def main():
    res.update({"utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
                "numpy": np.__version__, "mpmath": mp.__version__,
                "protocol_sha256": sha(PROTOCOL), "script_sha256": sha(Path(__file__))})
    res["instrument_gate"] = gate(); save(); print("gate", res["instrument_gate"], flush=True)
    if not res["instrument_gate"]["passed"]:
        return
    r1, Rlam = a1(); res["A1"] = r1; save(); print("A1", r1, flush=True)
    res["A3"] = a3(Rlam); save(); print("A3", res["A3"], flush=True)
    del Rlam
    res["A4"] = a4(); save(); print("A4", res["A4"]["P4"], flush=True)
    res["A5"] = a5(); save(); print("A5", res["A5"], flush=True)
    res["A2"] = a2(); save(); print("A2", res["A2"], flush=True)


if __name__ == "__main__":
    main()
