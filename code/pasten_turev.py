"""Pasten (2022) türevleri: verilen a + b = c için, (2.1) koşulunu sağlayan en küçük sup-normlu ψ.

Kaba kuvvet, kutu [-B, B]^N içinde (N = ω(abc)); bellek dostu (dış döngü tek koordinat).
Laniewski–Müller'in (arXiv 2610.26490) hesaplarını bağımsız olarak yeniden üretmek için yazıldı.

Kullanım ve 2026-12-11'de alınan çıktı:
  python -I code/pasten_turev.py 1 80 30        -> norm 4, bağımsız 4: ψ = (-3, -4, 3)
  python -I code/pasten_turev.py 1 2400 30      -> norm 6, bağımsız 20: ψ = (9, -20, -11, 20)
  python -I code/pasten_turev.py 3 125 30       -> norm 6, bağımsız 6: ψ = (1, -2, 6)
  python -I code/pasten_turev.py 1 4374 30      -> norm 14, bağımsız 23: ψ = (-23, -4, -23, -17)
  python -I code/pasten_turev.py 2 6436341 700  -> norm 46, bağımsız 601: ψ = (-601, 38, 586, 79)  (~45 sn)
Beşi de Laniewski–Müller'in Tablo 1'iyle aynı (bağımsız en küçük normlar 4, 6, 20, 23, 601).
"Bağımsız" = W^ψ(a, b) ≠ 0. Bulunan değer B'den küçükse, o kutu için kesin en küçüktür.
"""
import sys
import numpy as np
from fractions import Fraction as Fr
from math import lcm

def fac(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0: f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def solve(a, b, B):
    c = a + b
    F = {x: fac(x) for x in (a, b, c)}
    P = sorted(set().union(*F.values()))
    al = [Fr(a * F[a].get(p, 0), p) + Fr(b * F[b].get(p, 0), p) - Fr(c * F[c].get(p, 0), p) for p in P]
    L = lcm(*[x.denominator for x in al]); al = np.array([int(x * L) for x in al], dtype=np.int64)
    w = np.array([Fr(F[b].get(p, 0), p) - Fr(F[a].get(p, 0), p) for p in P]); wl = lcm(*[x.denominator for x in w])
    w = np.array([int(x * wl) for x in w], dtype=np.int64)  # W ∝ w·ψ
    k = int(np.argmax(np.abs(al))); o = [i for i in range(len(P)) if i != k]
    r = np.arange(-B, B + 1)
    inner = np.array(np.meshgrid(*[r] * (len(o) - 1), indexing="ij")).reshape(len(o) - 1, -1).T
    best_any, best_ind = (B + 1, None), (B + 1, None)
    for x0 in r:
        G = np.column_stack([np.full(len(inner), x0), inner])
        s = G @ al[o]
        ok = s % al[k] == 0
        G, xk = G[ok], -s[ok] // al[k]
        X = np.zeros((len(G), len(P)), dtype=np.int64); X[:, o] = G; X[:, k] = xk
        nrm = np.abs(X).max(1)
        m = nrm > 0
        X, nrm = X[m], nrm[m]
        if len(X):
            i = nrm.argmin()
            if nrm[i] < best_any[0]: best_any = (int(nrm[i]), X[i].tolist())
            ind = (X @ w) != 0
            if ind.any():
                j = np.nonzero(ind)[0][nrm[ind].argmin()]
                if nrm[j] < best_ind[0]: best_ind = (int(nrm[j]), X[j].tolist())
    return P, best_any, best_ind

a, b, B = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
P, x, y = solve(a, b, B)
print(f"{a}+{b}={a+b} asallar {P} | en kucuk norm {x} | bagimsiz {y}  (kutu B={B})")
