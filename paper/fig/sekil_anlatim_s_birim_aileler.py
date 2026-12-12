"""Anlatim sayfasi, Sekil F ve G: baska asal ciftleri, abc kalitesi ve tekrar eden yapi.

F: {2,3}, {2,5}, {2,7}, {3,5} duzlemlerinde ortak carpani olmayan x + y = z cozumleri (kalin) ve
ortak carpanla carpilmis kopyalari (ince). 2 olmayan kumede cozum yoktur (tek + tek = cift).
G: tekrar, ortak carpanla carpmaktir; bu, us duzleminde bir otelemedir. Ortak carpana bolunce butun
kopyalar x/z oraninin birkac degerine coker (x + y = z, x/z + y/z = 1 ile ayni).
Aramalar 10^12'ye (iki asal) ve 10^9'a (uc asal) kadar; listeler bu araliklar icin.
"""
from math import gcd, log
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent


def units(P, B):
    S = {1}
    for p in P:
        S = {s * p ** k for s in S for k in range(60) if s * p ** k <= B}
    return sorted(S)


def prim(P, B):
    S = units(P, B); Ss = set(S)
    return [(x, y, x + y) for i, x in enumerate(S) for y in S[i:] if x + y in Ss and gcd(x, y) == 1]


def rad(n):
    r, p = 1, 2
    while p * p <= n:
        if n % p == 0:
            r *= p
            while n % p == 0: n //= p
        p += 1
    return r * (n if n > 1 else 1)


def expo(n, P):
    e = []
    for p in P:
        k = 0
        while n % p == 0: n //= p; k += 1
        e.append(k)
    return e


PAIRS = [(2, 3), (2, 5), (2, 7), (3, 5)]
PR = {P: prim(P, 10 ** 12) for P in PAIRS}
assert [len(PR[P]) for P in PAIRS] == [4, 2, 2, 0]
P3 = prim((2, 3, 5), 10 ** 9)
Q = sorted(((log(z) / log(rad(x * y * z)), x, y, z) for x, y, z in P3), reverse=True)
COLS = ["#c0392b", "#1f5fa8", "#2e8b57", "#8e44ad"]
T = {"en": ("{%s, %s}: %d sums", "no sums: odd + odd is even", "a (power of %d)", "b (power of %d)",
            "The repetition is a third direction: the common factor", "power of 2 in the common factor",
            "power of 3 in the common factor", "type of sum",
            "Divide out the common factor: every copy falls on a few values of x / z", "x / z",
            "{2, 3}: 4 sums, %d points", "{2, 3, 5}: %d sums, %d points"),
     "tr": ("{%s, %s}: %d toplam", "toplam yok: tek + tek çifttir", "a (%d'nin üssü)", "b (%d'ün üssü)",
            "Tekrar üçüncü bir yön: ortak çarpan", "ortak çarpandaki 2'nin üssü",
            "ortak çarpandaki 3'ün üssü", "toplam türü",
            "Ortak çarpanı bölünce bütün kopyalar x / z'nin birkaç değerine düşer", "x / z",
            "{2, 3}: 4 toplam, %d nokta", "{2, 3, 5}: %d toplam, %d nokta")}
A = 10
for lang, t in T.items():
    fig, axs = plt.subplots(1, 4, figsize=(16, 4.3))
    for ax, P in zip(axs, PAIRS):
        pts = {u: tuple(expo(u, P)) for u in units(P, 10 ** 15) if max(expo(u, P)) <= A}
        ax.scatter(*zip(*pts.values()), s=6, color="#bbb")
        for k, (x, y, z) in enumerate(PR[P]):
            for g in (1, P[0] * P[1], (P[0] * P[1]) ** 2, (P[0] * P[1]) ** 3):
                e = [pts.get(g * v) for v in (x, y, z)]
                if None in e: continue
                ax.plot([e[0][0], e[2][0], e[1][0]], [e[0][1], e[2][1], e[1][1]], color=COLS[k],
                        lw=2.4 if g == 1 else 1, alpha=1 if g == 1 else .45)
        ax.set(xlim=(-.5, A + .5), ylim=(-.5, A + .5), aspect="equal", xlabel=t[2] % P[0], ylabel=t[3] % P[1])
        ax.set_title(t[0] % (P[0], P[1], len(PR[P])) if PR[P] else "{%d, %d}: " % P + t[1], fontsize=10)
    fig.tight_layout(); fig.savefig(OUT / f"explainer-s-unit-pairs-{lang}.png", dpi=150, bbox_inches="tight"); plt.close(fig)

    fig = plt.figure(figsize=(13, 5))
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    for k, (x, y, z) in enumerate(PR[(2, 3)]):
        U, V = np.meshgrid(range(5), range(5))
        ax.scatter(U.ravel(), V.ravel(), np.full(25, k), color=COLS[k], s=18)
    ax.set(xlabel=t[5], ylabel=t[6], zlabel=t[7], xticks=range(5), yticks=range(5), zticks=range(4))
    ax.set_zticklabels([f"{x}+{y}={z}" for x, y, z in PR[(2, 3)]], fontsize=8)
    ax.set_title(t[4], fontsize=10)
    b = fig.add_subplot(1, 2, 2)
    r23 = sorted({v for x, y, z in PR[(2, 3)] for v in (x / z, y / z)})
    r235 = sorted({v for x, y, z in P3 for v in (x / z, y / z)})
    b.scatter(r235, [0] * len(r235), s=30, color="#1f5fa8", label=t[11] % (len(P3), len(r235)))
    b.scatter(r23, [1] * len(r23), s=40, color="#c0392b", label=t[10] % len(r23))
    b.set(yticks=[0, 1], yticklabels=["{2,3,5}", "{2,3}"], xlabel=t[9], xlim=(-.02, 1.02), ylim=(-.6, 1.8))
    b.legend(fontsize=8.5, loc="upper center"); b.set_title(t[8], fontsize=10)
    fig.savefig(OUT / f"explainer-s-unit-scale-{lang}.png", dpi=150, bbox_inches="tight"); plt.close(fig)
    print("ok", lang)
print(len(P3), [(round(q, 3), x, y, z) for q, x, y, z in Q[:6]])
