"""KS-06 synthetic frequency/growth experiment; immutable calibration and run records."""
import argparse, hashlib, json
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
import scipy
from scipy.optimize import least_squares

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'audit/ks06-results'
PROTOCOL=ROOT/'audit/ks06-protocol-2026-11-29.md'

def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def generate(beta,gamma,start,seed):
    u=np.linspace(start,start+6,2048,endpoint=False)
    y=np.exp(beta*(u-(start+3)))*np.cos(gamma*u)
    if seed is not None:
        y=y+np.random.default_rng(seed).normal(0,.01*np.sqrt(np.mean(y*y)),len(y))
    return u,y

def estimate(u,y):
    # Normalize observed amplitude only; no access to generating parameters.
    y=y/np.sqrt(np.mean(y*y))
    n=len(u); z=np.abs(np.fft.rfft((y-y.mean())*np.hanning(n),n=8*n))
    freq=2*np.pi*np.fft.rfftfreq(8*n,d=u[1]-u[0])
    ids=np.flatnonzero((freq>=8)&(freq<=28)); k=ids[np.argmax(z[ids])]
    a,b,c=np.log(np.maximum(z[k-1:k+2],np.finfo(float).tiny))
    shift=.5*(a-c)/(a-2*b+c)
    gamma=float(freq[k]+shift*(freq[1]-freq[0]))
    centers=[]; amps=[]
    for ix in np.array_split(np.arange(n),8):
        t=u[ix]; yy=y[ix]
        design=np.column_stack([np.cos(gamma*t),np.sin(gamma*t),np.ones(len(t))])
        coeff=np.linalg.lstsq(design,yy,rcond=None)[0]
        amps.append(np.hypot(coeff[0],coeff[1])); centers.append(t.mean())
    beta=float(np.polyfit(centers,np.log(amps),1)[0])
    v=u-u.mean()
    def residual(params):
        b,g=params; env=np.exp(b*v)
        design=np.column_stack([env*np.cos(g*u),env*np.sin(g*u),np.ones(n)])
        coeff=np.linalg.lstsq(design,y,rcond=None)[0]
        return design@coeff-y
    fit=least_squares(residual,[np.clip(beta,-.99,.99),np.clip(gamma,8.01,27.99)],
                      bounds=([-1,8],[1,28]),ftol=1e-12,xtol=1e-12,gtol=1e-12,max_nfev=200)
    return dict(gamma_fft=gamma,beta_envelope=beta,beta_fit=float(fit.x[0]),gamma_fit=float(fit.x[1]),
                fit_success=bool(fit.success),fit_nfev=int(fit.nfev),fit_rms=float(np.sqrt(np.mean(fit.fun**2))))

def case(beta,gamma,start,seed):
    u,y=generate(beta,gamma,start,seed); e=estimate(u,y)
    errors=dict(gamma_fft=abs(e['gamma_fft']-gamma),beta_envelope=abs(e['beta_envelope']-beta),
                beta_fit=abs(e['beta_fit']-beta),gamma_fit=abs(e['gamma_fit']-gamma))
    limits=dict(gamma_fft=.10,beta_envelope=.03,beta_fit=.01,gamma_fit=.02)
    return dict(beta=beta,gamma=gamma,start=start,seed=seed,estimates=e,errors=errors,
                passed=bool(e['fit_success'] and all(errors[k]<=limits[k] for k in limits)))

def meta():
    return dict(utc=datetime.now(timezone.utc).isoformat(),numpy=np.__version__,scipy=scipy.__version__,
                protocol_sha256=digest(PROTOCOL),script_sha256=digest(Path(__file__)))

def save(name,data):
    OUT.mkdir(exist_ok=True); path=OUT/name
    if path.exists(): raise FileExistsError(f'Preserving existing record: {path}')
    path.write_text(json.dumps(data,indent=2),encoding='utf-8')

def calibrate():
    rows=[case(b,g,0,seed) for b in (.2,.6) for g in (12,18) for seed in (None,9101)]
    u,y=generate(.6,18,0,None); base=estimate(u,y); scaled=estimate(u,7*y)
    changed_beta=estimate(*generate(.2,18,0,None)); changed_freq=estimate(*generate(.6,12,0,None))
    keys=['gamma_fft','beta_envelope','beta_fit','gamma_fit']
    invariance=max(abs(base[k]-scaled[k]) for k in keys)
    db=abs(base['beta_envelope']-changed_beta['beta_envelope'])
    dg=abs(base['gamma_fft']-changed_beta['gamma_fft'])
    gf=abs(base['gamma_fft']-changed_freq['gamma_fft'])
    controls=dict(amplitude_invariance_error=invariance,beta_change=db,fft_change_under_beta=dg,
                  fft_change_under_gamma=gf,constant_beta_rejected=sum(abs(r['beta'])>.03 for r in rows))
    controls['passed']=bool(invariance<=1e-7 and db>=.30 and dg<=.10 and gf>=5.8 and controls['constant_beta_rejected']==8)
    result=meta(); result.update(cases=rows,controls=controls,passed=all(r['passed'] for r in rows) and controls['passed'])
    save('calibration.json',result)
    print(json.dumps(result))
    if not result['passed']:raise SystemExit(1)

def run():
    cal=json.loads((OUT/'calibration.json').read_text())
    assert cal['passed'] and cal['protocol_sha256']==digest(PROTOCOL) and cal['script_sha256']==digest(Path(__file__))
    rows=[case(b,g,start,seed) for start in (2,8) for g in (14,21) for seed in (None,1729,1730,1731) for b in (.3,.5,.7)]
    groups=[]
    for i in range(0,len(rows),3):
        rs=rows[i:i+3]; peaks=[r['estimates']['gamma_fft'] for r in rs]; betas=[r['estimates']['beta_envelope'] for r in rs]
        spread=max(peaks)-min(peaks); gap=min(np.diff(betas))
        groups.append(dict(start=rs[0]['start'],gamma=rs[0]['gamma'],seed=rs[0]['seed'],fft_spread=spread,
                           min_beta_gap=float(gap),passed=bool(spread<=.10 and gap>=.10)))
    result=meta();result.update(cases=rows,groups=groups,passed=all(r['passed'] for r in rows+groups))
    result['max_errors']={k:max(r['errors'][k] for r in rows) for k in rows[0]['errors']}
    save('results.json',result)
    print(json.dumps(dict(passed=result['passed'],case_passes=sum(r['passed'] for r in rows),group_passes=sum(r['passed'] for r in groups),max_errors=result['max_errors'])))
    if not result['passed']:raise SystemExit(1)

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('stage',choices=['calibrate','run']);args=parser.parse_args()
    calibrate() if args.stage=='calibrate' else run()
