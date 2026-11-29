"""KS-11: gain against cost, and where the exponent 1/2 comes from; see audit/ks11-protocol-2026-11-29.md."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import mpmath
from mpmath import mp

mp.dps = 50
ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks11-results" / "results.json"
PROTOCOL = ROOT / "audit" / "ks11-protocol-2026-11-29.md"
XS = [mp.mpf(10) ** e for e in range(3, 10)]


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def R(m, x, k, gain="m"):
    g = m if gain == "m" else mp.sqrt(m)
    return (m ** k + x) / (g * x)


def golden(f, a, b, it=200):
    phi = (mp.sqrt(5) - 1) / 2
    c, d = b - phi * (b - a), a + phi * (b - a)
    for _ in range(it):
        if f(c) < f(d):
            b, d = d, c
            c = b - phi * (b - a)
        else:
            a, c = c, d
            d = a + phi * (b - a)
    return (a + b) / 2


def mstar(x, k, gain="m"):
    # golden search in log m for scale robustness
    f = lambda u: R(mp.e ** u, x, k, gain)
    return mp.e ** golden(f, mp.mpf(0), mp.log(x))


def slope(vals):
    lx = [mp.log(x) for x in XS]
    ly = [mp.log(v) for v in vals]
    n = len(lx)
    mx, my = sum(lx) / n, sum(ly) / n
    return sum((a - mx) * (b - my) for a, b in zip(lx, ly)) / sum((a - mx) ** 2 for a in lx)


def closed(x, k):
    return (x / (k - 1)) ** (mp.mpf(1) / k)


def main():
    gate = {}
    gate["known_k2_x100"] = abs(closed(mp.mpf(100), 2) - 10) < mp.mpf(10) ** -40 and abs(R(mp.mpf(10), mp.mpf(100), 2) - mp.mpf("0.2")) < mp.mpf(10) ** -40
    errs = []
    for k in (2, 3):
        for x in (mp.mpf(10) ** 3, mp.mpf(10) ** 6, mp.mpf(10) ** 9):
            errs.append(abs(mstar(x, k) / closed(x, k) - 1))
    gate["minimiser_matches_closed_form"] = max(errs) <= mp.mpf(10) ** -20
    gate["minimiser_max_rel_error"] = mpmath.nstr(max(errs), 5)
    broken = {}
    for k in (2, 3):
        s = slope([R(mstar(x, k, "sqrt"), x, k, "sqrt") for x in XS])
        broken[k] = s
    gate["broken_control_slopes"] = {k: mpmath.nstr(v, 12) for k, v in broken.items()}
    gate["broken_control_differs"] = all(abs(broken[k] + mp.mpf(1) / k) > mp.mpf("0.05") for k in (2, 3))
    gate["passed"] = bool(gate["known_k2_x100"] and gate["minimiser_matches_closed_form"] and gate["broken_control_differs"])

    records = []
    if gate["passed"]:
        for k in (2, 3):
            s = slope([R(mstar(x, k), x, k) for x in XS])
            records.append(dict(name=f"slope_k{k}", passed=bool(abs(s + mp.mpf(1) / k) <= mp.mpf(10) ** -10),
                                slope=mpmath.nstr(s, 15), expected=mpmath.nstr(-mp.mpf(1) / k, 15)))
        ratios = [mstar(x, 2) / mp.sqrt(x) for x in XS]
        spread = (max(ratios) - min(ratios)) / min(ratios)
        records.append(dict(name="mstar_over_sqrt_x_constant", passed=bool(spread <= mp.mpf(10) ** -10),
                            ratio=mpmath.nstr(ratios[0], 15), relative_spread=mpmath.nstr(spread, 5)))
        ints = []
        for x in XS:
            m0 = mstar(x, 2)
            cands = [max(1, int(mp.floor(m0))), int(mp.ceil(m0))]
            ints.append(min(R(mp.mpf(c), x, 2) for c in cands))
        s = slope(ints)
        records.append(dict(name="integer_m_slope_k2", passed=bool(abs(s + mp.mpf("0.5")) <= mp.mpf(10) ** -3),
                            slope=mpmath.nstr(s, 15)))
    result = dict(utc=datetime.now(timezone.utc).isoformat(), mpmath=mpmath.__version__, dps=mp.dps,
                  protocol_sha256=sha(PROTOCOL), script_sha256=sha(Path(__file__)), instrument_gate=gate,
                  checks=records, passed=bool(gate["passed"] and len(records) == 4 and all(r["passed"] for r in records)))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(result, indent=2, default=str), encoding="utf-8")
    print(json.dumps(result, default=str))
    if not result["passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
