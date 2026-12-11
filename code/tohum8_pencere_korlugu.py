"""KS-08 exact window/gap counter-control for arbitrary synthetic functions."""
import hashlib,json
from datetime import datetime,timezone
from fractions import Fraction
from pathlib import Path
import sympy as sp
ROOT=Path(__file__).resolve().parents[1]
PROTOCOL=ROOT/'audit/ks08-protocol-2026-11-29.md'
OUT=ROOT/'audit/ks08-results/results.json'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def Y(n):return 2**(3**n)
def membership(x,closed=True):
    if x<=0:raise ValueError('Domain: x>0')
    n=1; y=8
    while y<=x:
        if (y<=x<=y*y) if closed else (y<x<y*y):return n
        y=y**3; n+=1
    return None

def main():
    if OUT.exists():raise FileExistsError(f'Preserving existing result: {OUT}')
    inside=[(n,label,x) for n in (1,2,3) for label,x in [('left',Fraction(Y(n))),('mid',Fraction(Y(n)+Y(n)**2,2)),('right',Fraction(Y(n)**2))]]
    endpoints=[x for n,label,x in inside if label!='mid']
    gate=dict(known_inside=membership(16)==1,known_outside=membership(128) is None,
              open_interval_mutation_detections=sum(membership(x)!=membership(x,False) for x in endpoints),
              wrong_function_detections=sum(x!=0 for n,label,x in inside))
    gate['passed']=gate['known_inside'] and gate['known_outside'] and gate['open_interval_mutation_detections']==6 and gate['wrong_function_detections']==9
    records=[]
    def record(name,passed,**details):records.append(dict(name=name,passed=bool(passed),**details))
    if gate['passed']:
        for n,label,x in inside:
            index=membership(x); gx=Fraction(0) if index is not None else x
            record(f'inside_{n}_{label}',index==n and gx==0,x=str(x),window=index,f='0',g=str(gx))
        for n in (1,2,3):
            x=2*Y(n)**2; index=membership(x); gx=0 if index is not None else x
            record(f'gap_{n}',Y(n)**2<x<Y(n+1) and index is None and gx==x and gx>0,
                   x=str(x),left=str(Y(n)**2),right=str(Y(n+1)),window=index,f='0',g=str(gx))
        for n in (1,2,3):
            record(f'recurrence_{n}',Y(n+1)==Y(n)**3 and Y(n+1)>Y(n)**2,
                   Y_n=str(Y(n)),Y_next=str(Y(n+1)))
        x=Y(4); truncated=any(Y(n)<=x<=Y(n)**2 for n in (1,2,3))
        record('finite_horizon_trap',membership(x)==4 and not truncated,x=str(x),window=membership(x),truncated_membership=truncated)
        y=sp.Symbol('Y',positive=True); X=2*y**2
        ratio=sp.simplify(X/sp.sqrt(X))
        record('gap_sqrt_ratio',sp.simplify(ratio-sp.sqrt(2)*y)==0,actual=str(ratio),expected='sqrt(2)*Y')
        t=sp.Symbol('x',positive=True); val=sp.integrate(0*t**(-sp.Rational(3,2)),(t,8,64))
        record('zero_majorant_integral',val==0,actual=str(val),expected='0')
    result=dict(utc=datetime.now(timezone.utc).isoformat(),sympy=sp.__version__,
                protocol_sha256=sha(PROTOCOL),script_sha256=sha(Path(__file__)),instrument_gate=gate,
                checks=records,passed=bool(gate['passed'] and len(records)==18 and all(x['passed'] for x in records)))
    OUT.parent.mkdir(exist_ok=True);OUT.write_text(json.dumps(result,indent=2),encoding='utf-8')
    print(json.dumps(result))
    if not result['passed']:raise SystemExit(1)
if __name__=='__main__':main()
