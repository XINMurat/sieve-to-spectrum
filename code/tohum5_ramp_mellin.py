"""KS-05: finite ramp Mellin consistency; see audit/ks05-protocol-2026-11-29.md."""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import mpmath
from mpmath import mp

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audit" / "ks05-results"
PROTOCOL = ROOT / "audit" / "ks05-protocol-2026-11-29.md"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def lam(n):
    if n < 2:
        return mp.mpf(0)
    for p in range(2, n + 1):
        if n % p == 0:
            m = n
            while m % p == 0:
                m //= p
            return mp.log(p) if m == 1 else mp.mpf(0)


def chi(q, j, n):
    if q == 1:
        return mp.mpc(1)
    if n % 5 == 0:
        return mp.mpc(0)
    index = {1: 0, 2: 1, 4: 2, 3: 3}[n % 5]
    return mp.j ** ((index * j) % 4)


def coefficients(q, j, N, wrong_log=False):
    return [(n, (mp.log(n) if wrong_log else lam(n)) * chi(q, j, n))
            for n in range(1, N + 1)]


def integral(coeffs, s):
    # t=1/y. Evaluate the original finite ramp sum, not its transform.
    terms = [(n, c) for n, c in coeffs if c != 0]
    cuts = sorted({mp.mpf(0), mp.mpf(1)} | {mp.mpf(1)/n for n, c in terms})
    def integrand(t):
        if t == 0:
            return mp.mpc(0)  # endpoint value is immaterial to this integral
        ramp = mp.fsum(c * max(1/(n*t)-1, 0) for n, c in terms)
        return ramp * t ** (s-1)
    return mp.fsum(mp.quad(integrand, [a, b]) for a, b in zip(cuts, cuts[1:]))


def reference(coeffs, s):
    return mp.fsum(c * mp.mpf(n)**(-s) for n, c in coeffs)/(s*(s-1))


def text(x):
    return mp.nstr(x, 70)


def pair(z):
    return [text(z.real), text(z.imag)]


def save(name, value):
    OUT.mkdir(exist_ok=True)
    path = OUT / name
    if path.exists():
        raise FileExistsError(f"Preserving existing run: {path}")
    path.write_text(json.dumps(value, indent=2, ensure_ascii=False), encoding="utf-8")


def calibrate():
    errors = []
    for dps in (40, 60):
        with mp.workdps(dps):
            for s in (mp.mpc(3), mp.mpc(3, 1)):
                c = [(3, mp.mpc(1))]
                errors.append(text(abs(integral(c, s)-reference(c, s))))
    with mp.workdps(80):
        worst = max(map(mp.mpf, errors))
        result = dict(errors=errors, passed=bool(worst < mp.mpf("1e-30")),
                      tolerance=text(max(mp.mpf("1e-30"), 1000*worst)),
                      protocol_sha256=sha(PROTOCOL), script_sha256=sha(Path(__file__)),
                      utc=datetime.now(timezone.utc).isoformat())
    save("calibration.json", result)
    print(json.dumps(result))
    if not result["passed"]:
        raise SystemExit(1)


def run():
    cal = json.loads((OUT/"calibration.json").read_text())
    assert cal["passed"] and cal["protocol_sha256"] == sha(PROTOCOL)
    assert cal["script_sha256"] == sha(Path(__file__))
    mp.dps = 80
    tol = mp.mpf(cal["tolerance"])
    cases, singles, controls, tails = [], [], [], []
    assert lam(1) == 0 and lam(4) == mp.log(2) and lam(8) == mp.log(2) and lam(6) == 0
    for j in range(4):
        for a in range(5):
            for b in range(5):
                assert chi(5,j,a*b) == chi(5,j,a)*chi(5,j,b)
    for dps in (40, 60):
        with mp.workdps(dps):
            for im in (0, 1):
                s = mp.mpc(2, im)
                for n in (1, 2, 4):
                    err = abs(integral([(n,mp.mpc(1))],s)-reference([(n,mp.mpc(1))],s))
                    singles.append(dict(dps=dps,n=n,im=im,error=text(err),passed=bool(err<=tol)))
                for q,j in [(1,0)]+[(5,j) for j in range(4)]:
                    c=coefficients(q,j,32)
                    val=integral(c,s); ref=reference(c,s); err=abs(val-ref)
                    cases.append(dict(dps=dps,q=q,j=j,im=im,integral=pair(val),reference=pair(ref),error=text(err),passed=bool(err<=tol)))
                    if dps == 40:
                        for kind, alt in [("log_n",coefficients(q,j,32,True)),("chi_squared",coefficients(q,2*j,32))]:
                            err=abs(integral(alt,s)-ref)
                            invariant=kind=="chi_squared" and j==0
                            controls.append(dict(kind=kind,q=q,j=j,im=im,error=text(err),invariant=invariant,passed=bool(err<=tol if invariant else err>mp.mpf("1e-8"))))
    stability=[]
    for a,b in zip(cases[:10],cases[10:]):
        assert (a['q'],a['j'],a['im']) == (b['q'],b['j'],b['im'])
        err=abs(mp.mpc(*a['integral'])-mp.mpc(*b['integral']))
        stability.append(dict(q=a['q'],j=a['j'],im=a['im'],error=text(err),passed=bool(err<=tol)))
    with mp.workdps(60):
        for im in (0,1):
            s=mp.mpc(2,im)
            full=-mp.diff(mp.zeta,s)/(mp.zeta(s)*s*(s-1))
            for N in (32,64,128):
                err=abs(reference(coefficients(1,0,N),s)-full)
                bound=(mp.log(N)+1)/(N*abs(s*(s-1)))
                tails.append(dict(N=N,im=im,error=text(err),bound=text(bound),passed=bool(err<=bound+tol)))
    src=Path(r"C:/TRAE/riemann-lean/lean/src/Development/AutomorphicArithmetic/DedekindLFunctions")
    result=dict(utc=datetime.now(timezone.utc).isoformat(),mpmath=mpmath.__version__,
                protocol_sha256=sha(PROTOCOL),script_sha256=sha(Path(__file__)),
                source_hashes={n:sha(src/n) for n in ['CharFamily.lean','LandauTheorems/MellinRamp.lean']},
                tolerance=cal['tolerance'],coefficient_controls_passed=True,
                cases=cases,single_ramps=singles,negative_and_invariant_controls=controls,
                precision_stability=stability,tail_checks=tails)
    result['passed']=all(r['passed'] for group in (cases,singles,controls,stability,tails) for r in group)
    save('results.json',result)
    print(json.dumps(dict(passed=result['passed'],finite_cases=len(cases),controls=len(controls),max_error=text(max(mp.mpf(r['error']) for r in cases)),tail_checks=len(tails))))
    if not result['passed']:
        raise SystemExit(1)


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('stage',choices=['calibrate','run'])
    args=parser.parse_args()
    calibrate() if args.stage=='calibrate' else run()
