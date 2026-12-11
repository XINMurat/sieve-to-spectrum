"""KS-07: exact symbolic cancellation controls, not a Lean proof replay."""
import hashlib,json
from pathlib import Path
from datetime import datetime,timezone
import sympy as sp
ROOT=Path(__file__).resolve().parents[1]
PROTOCOL=ROOT/'audit/ks07-protocol-2026-11-29.md'
OUT=ROOT/'audit/ks07-results/results.json'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def zero(x):return sp.cancel(x)==0

def main():
    if OUT.exists():raise FileExistsError(f'Preserving existing result: {OUT}')
    s,r,r1,r2=sp.symbols('s rho rho1 rho2')
    c,d=sp.symbols('c d',nonzero=True)
    a,b,cp=sp.symbols('a b c_positive',positive=True)
    G=sp.Symbol('G',real=True)
    P=c/(s-r)
    gate=dict(known_zero=bool(zero((s+1)-(s+1))),known_nonzero=bool(not zero(c*d)),
              wrong_sign_detected=bool(not zero(P+P)),wrong_sign_residue=bool(zero(sp.limit((s-r)*(P+P),s,r)-2*c)))
    result=dict(utc=datetime.now(timezone.utc).isoformat(),sympy=sp.__version__,
                protocol_sha256=sha(PROTOCOL),script_sha256=sha(Path(__file__)),instrument_gate=gate)
    records=[]
    def check(name,actual,expected,condition=''):
        passed=(actual==expected) if isinstance(actual,bool) else zero(actual-expected)
        records.append(dict(name=name,actual=str(actual),expected=str(expected),condition=condition,passed=bool(passed)))
    if all(gate.values()):
        Q=c/(s-r1)-c/(s-r2)
        check('01_duplicate_positive',G+G,2*G)
        check('02_duplicate_signed',G-G,0)
        check('03_common_pole_positive',P+P,2*P,'s != rho')
        check('04_common_pole_signed',P-P,0,'s != rho')
        check('05_same_residue_nonzero',bool(((a+b)*c).is_nonzero),True,'a,b > 0; c != 0')
        check('06_positive_residue',bool(((a+b)*cp).is_positive),True,'a,b,c_positive > 0')
        check('07_distinct_pole_identity',Q,c*(r1-r2)/((s-r1)*(s-r2)),'s != rho1,rho2')
        numerator=sp.fraction(sp.factor(sp.cancel(Q)))[0]
        check('08_distinct_pole_nonzero',bool(sp.factor(numerator.subs(r1,r2+d)).is_nonzero),True,'rho1=rho2+d; c,d != 0')
        check('09_residue_first',sp.limit((s-r1)*Q,s,r1),c,'rho1 != rho2')
        check('10_residue_second',sp.limit((s-r2)*Q,s,r2),-c,'rho1 != rho2')
        check('11_zero_coefficient_boundary',Q.subs(c,0),0,'boundary outside c != 0')
        check('12_coincident_poles_boundary',Q.subs(r1,r2),0,'s != rho2; boundary outside distinct poles')
        check('13_positive_weights_opposite_residues',1*P+1*(-P),0,'positive weights, opposite residues; s != rho')
        check('14_rational_spot_check',Q.subs({c:3,r1:1,r2:2,s:4}),-sp.Rational(1,2))
    result.update(checks=records,passed=bool(all(gate.values()) and len(records)==14 and all(x['passed'] for x in records)))
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(result,ensure_ascii=False))
    if not result['passed']:raise SystemExit(1)
if __name__=='__main__':main()
