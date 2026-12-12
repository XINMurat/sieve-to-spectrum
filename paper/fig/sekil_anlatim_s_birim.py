"""Anlatim sayfasi, Sekil E: us koordinatinda carpma duz, toplama paramparca.

Yalniz 2 ve 3 eksenleri: x = 2^a 3^b noktasi (a, b). Sol: p = 101 Fermat bolumu seritleri;
x6 carpimi (1, 1) otelemesi. Sag: x + y = z denkleminin x, y, z hepsi 2^a 3^b olan tum cozumleri
(a, b <= A). Ortak carpani olmayan (ilkel) cozumler 1+1=2, 1+2=3, 1+3=4, 1+8=9 (S-birim denklemi;
kod araliktaki tam listeyi kontrol eder); digerlerinin hepsi bunlarin otelemesi.
"""
from math import gcd
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent
A = 12
p = 101
S = {2 ** a * 3 ** b: (a, b) for a in range(3 * A) for b in range(2 * A)}
pts = {v: e for v, e in S.items() if e[0] <= A and e[1] <= A}
sol = [(x, y, x + y) for x in pts for y in pts if x <= y and (x + y) in pts]
prim = sorted({(x, y, z) for x, y, z in sol if gcd(x, y) == 1})
big = [(x, y, x + y) for x in S for y in S if x <= y and gcd(x, y) == 1 and (x + y) in S]
assert sorted(big) == [(1, 1, 2), (1, 2, 3), (1, 3, 4), (1, 8, 9)], big
assert prim == [(1, 1, 2), (1, 2, 3), (1, 3, 4), (1, 8, 9)]
q = lambda i: ((pow(i, p - 1, p * p) - 1) // p) % p
R = np.array([[q(2 ** a * 3 ** b) / p for a in range(A + 1)] for b in range(A + 1)])
COL = {(1, 1, 2): "#c0392b", (1, 2, 3): "#1f5fa8", (1, 3, 4): "#2e8b57", (1, 8, 9): "#8e44ad"}
T = {"en": ("Multiplication is straight: ×6 is the step (1, 1)", "Addition breaks up: only 4 coprime x + y = z among numbers 2^a·3^b",
            "a (power of 2)", "b (power of 3)", "Fermat quotient q_101 / 101", "×6", "the same, multiplied by 6, 36, 216, 1296"),
     "tr": ("Çarpma düz: ×6, (1, 1) adımı", "Toplama paramparça: 2^a·3^b sayıları arasında yalnızca 4 aralarında asal x + y = z",
            "a (2'nin üssü)", "b (3'ün üssü)", "Fermat bölümü q_101 / 101", "×6", "aynıları ×6, ×36, ×216, ×1296")}
for lang, t in T.items():
    fig, (l, r) = plt.subplots(1, 2, figsize=(13, 5.6))
    im = l.imshow(R, origin="lower", cmap="viridis", interpolation="nearest", extent=[-.5, A + .5, -.5, A + .5])
    for k in range(0, 9, 4):
        l.annotate("", xy=(2 + k / 4 + 1, 2 + k), xytext=(2 + k / 4, 1 + k), arrowprops=dict(arrowstyle="->", color="white", lw=2))
    l.text(3.4, 1.4, t[5], color="white", fontsize=11)
    l.set(title=t[0], xlabel=t[2], ylabel=t[3]); l.title.set_fontsize(10)
    fig.colorbar(im, ax=l, label=t[4], fraction=.046)
    r.scatter(*zip(*pts.values()), s=8, color="#bbb")
    for x, y, z in sol:
        g = gcd(x, y)
        base = (x // g, y // g, z // g)
        e = [pts[x], pts[y], pts[z]]
        if g not in (1, 6, 36, 216, 1296):
            continue
        c, lw, al = (COL[base], 2.4, 1) if g == 1 else (COL[base], 1.2, .45)
        r.plot([e[0][0], e[2][0], e[1][0]], [e[0][1], e[2][1], e[1][1]], color=c, lw=lw, alpha=al)
        if g == 1:
            r.scatter(*zip(*e), s=30, color=c, zorder=3)
    for k, v in COL.items():
        r.plot([], [], color=v, lw=2.4, label=f"{k[0]} + {k[1]} = {k[2]}")
    r.plot([], [], color="#888", lw=.8, alpha=.5, label=t[6])
    r.set(title=t[1], xlabel=t[2], ylabel=t[3], xlim=(-.5, A + .5), ylim=(-.5, A + .5), aspect="equal")
    r.title.set_fontsize(10); r.legend(fontsize=8.5, loc="upper right")
    fig.tight_layout()
    fig.savefig(OUT / f"explainer-s-units-{lang}.png", dpi=150, bbox_inches="tight")
    print("ok", lang, len(sol))
