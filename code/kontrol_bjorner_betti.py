import itertools, numpy as np, sympy
def faces(n):
    F=set()
    for k in range(2,n+1):
        f=sympy.factorint(k)
        if all(e==1 for e in f.values()): F.add(tuple(sorted(f)))
    return F
def rank2(rows,ncols):
    # GF(2) rank using python ints as bitsets
    basis={}
    r=0
    for v in rows:
        while v:
            h=v.bit_length()-1
            if h in basis: v^=basis[h]
            else: basis[h]=v; r+=1; break
    return r
def betti(n):
    F=faces(n); byd={}
    for f in F: byd.setdefault(len(f)-1,[]).append(f)
    idx={d:{f:i for i,f in enumerate(sorted(L))} for d,L in byd.items()}
    D=max(byd); rk={0:0}
    for d in range(1,D+1):
        rows=[]
        for f in byd[d]:
            v=0
            for i in range(len(f)): v|=1<<idx[d-1][f[:i]+f[i+1:]]
            rows.append(v)
        rk[d]=rank2(rows,0)
    rk[D+1]=0
    # reduced: include empty face -> b0 reduced = |V|-1-rk1
    b={d:len(byd[d])-rk[d]-rk[d+1] for d in range(D+1)}; b[0]-=1
    return b
def formula(n):
    out={}
    for b in range(n//2+1,n+1):
        if b%2==0: continue
        f=sympy.factorint(b)
        if b>1 and all(e==1 for e in f.values()):
            k=len(f)-1; out[k]=out.get(k,0)+1
    return out
for n in (30,100,211,500,1000):
    B={k:v for k,v in betti(n).items() if v}; Fm=formula(n)
    print(n,B,Fm,B==Fm)
