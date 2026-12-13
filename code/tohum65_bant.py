"""KS-65: the smallest eigenvalue of the Weil form as the band widens (comparison with Zhu's Table 3).

Protocol: audit/ks65-protocol-2026-12-13.md
"""
import json
import sys
from multiprocessing import Pool
from pathlib import Path

import mpmath as mp

import tohum57_minimal_ozvektor as m

OUT = Path(__file__).resolve().parent.parent / "audit" / "ks65-results"
P14 = {2: 2, 3: 3, 4: 2, 5: 5, 7: 7, 8: 2, 9: 3, 11: 11, 13: 13}
P6 = {2: 2, 3: 3, 4: 2, 5: 5}
# (name, NMAX, powers, band, digits, quadrature factor)
JOBS = [("log14", 14, P14, 60, 160, 1), ("log14", 14, P14, 90, 160, 1), ("log14", 14, P14, 120, 160, 1),
        ("log14", 14, P14, 150, 160, 1), ("log14", 14, P14, 150, 220, 1), ("log14", 14, P14, 150, 160, 2),
        ("log6", 6, P6, 60, 120, 1), ("log6", 6, P6, 90, 120, 1), ("log6", 6, P6, 120, 120, 1)]


def parts(nmax, powers, omega, qf):
    """As tohum57.parts, with the band and the number of quadrature subintervals as parameters."""
    L = mp.log(nmax); K = int(mp.ceil(omega * L / (2 * mp.pi)))
    nu = [mp.mpf(j - K) - mp.mpf(1) / 2 for j in range(2 * K + 2)]
    w = [2 * mp.pi * v / L for v in nu]
    ncut = 8 * qf * int(mp.ceil(mp.mpf(omega) / 60))
    cut = mp.linspace(0, L, ncut + 1); k = lambda u: mp.exp(u / 2) / (2 * mp.sinh(u))
    cst = -(mp.log(4 * mp.pi) + mp.euler) * L - L * mp.log(mp.tanh(L / 2))
    P = {"pole": [], "arch": [], **{n: [] for n in powers}}
    for om in w[K + 1:]:
        im = dg = mp.mpf(0)
        for sg in (mp.mpf(1) / 2, -mp.mpf(1) / 2):
            a = mp.mpc(sg, om); e = mp.exp(a * L)
            s = (e - 1) / a; s1 = (e * (a * L - 1) + 1) / a ** 2
            im += s.imag; dg += 2 * (L * s - s1).real
        P["pole"].append((im, dg))
        ia = mp.quadgl(lambda u: mp.sin(om * u) * k(u), cut)
        d0 = mp.quadgl(lambda u: (2 * (L - u) * mp.cos(om * u) - 2 * L * mp.exp(-u / 2)) * k(u), cut)
        P["arch"].append((-ia, cst - d0))
        for n, p in powers.items():
            u = mp.log(n); c = mp.log(p) / mp.sqrt(n); e = mp.expj(om * u)
            P[n].append(((c * e).imag, 2 * ((L - u) * c * e).real))
    full = lambda v: ([-x[0] for x in reversed(v)] + [x[0] for x in v], [x[1] for x in reversed(v)] + [x[1] for x in v])
    return L, K, w, {key: full(v) for key, v in P.items()}


def solve(job):
    name, nmax, powers, omega, dps, qf = job
    m.NMAX, m.POWERS = nmax, powers
    mp.mp.dps = dps
    L, K, w, P = parts(nmax, powers, omega, qf)
    ev = m.solve(L, K, w, P)[0]
    lam = [float(mp.log10(abs(x))) for x in ev]
    out = {"name": name, "omega": omega, "dps": dps, "qf": qf, "dim": len(ev), "lam_min": mp.nstr(ev[0], 30),
           "positive": bool(ev[0] > 0), "log10_lam": lam, "n_large": sum(1 for x in ev if x > 0.5)}
    print(name, "band", omega, "dps", dps, "qf", qf, "dim", len(ev), "lam_min", mp.nstr(ev[0], 10),
          "large", out["n_large"], flush=True)
    return out


def main():
    with Pool(5) as pool:
        rows = pool.map(solve, JOBS, chunksize=1)
    mp.mp.dps = 60
    get = lambda name, om, dps=None, qf=1: mp.mpf(next(
        r for r in rows if r["name"] == name and r["omega"] == om and r["qf"] == qf
        and (dps is None or r["dps"] == dps) and (dps is not None or r["dps"] in (160, 120)))["lam_min"])
    rel = lambda a, b: abs(a - b) / abs(b)
    a14 = {om: get("log14", om, 160) for om in (60, 90, 120, 150)}
    a6 = {om: get("log6", om, 120) for om in (60, 90, 120)}
    g1 = rel(a14[60], mp.mpf("3.5894885e-47")) < mp.mpf(10) ** -6
    g2a, g2b = rel(a14[150], get("log14", 150, 220)), rel(a14[150], get("log14", 150, 160, 2))
    g3 = all(r["positive"] for r in rows) and a14[60] >= a14[90] >= a14[120] >= a14[150] and a6[60] >= a6[90] >= a6[120]
    gates = {"G1": bool(g1), "G2": bool(g2a < mp.mpf(10) ** -3 and g2b < mp.mpf(10) ** -6),
             "G2_precision_rel": float(g2a), "G2_quadrature_rel": float(g2b), "G3": bool(g3)}
    l14 = {om: float(mp.log10(v)) for om, v in a14.items()}
    large = {r["omega"]: r["n_large"] for r in rows if r["name"] == "log14" and r["dps"] == 160 and r["qf"] == 1}
    res = {"rows": rows, "gates": gates, "log10_lam_min_log14": l14,
           "lam_min_log6": {om: mp.nstr(v, 10) for om, v in a6.items()}, "n_large_log14": large}
    if gates["G1"] and gates["G2"] and gates["G3"]:
        r6a, r6b = a6[120] / mp.mpf("2.04305298687e-22"), a6[120] / mp.mpf("1.09e-22")
        res["predictions"] = {
            "P1": bool(-65.5 <= l14[150] <= -62.5),
            "P2": bool(abs(l14[150] - l14[120]) < 1),
            "P3": bool(mp.mpf(1) / 3 < r6a < 3 and mp.mpf(1) / 3 < r6b < 3),
            "P4": bool(all(abs(large[om] - want) <= 1 for om, want in ((90, 26), (120, 39), (150, 53))))}
    print(json.dumps({k: v for k, v in res.items() if k != "rows"}, indent=1))
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    sys.exit(main())
