"""Anlatim sayfasi, adim 2: buyukluge karsi bolunebilirlik.

(n, 2n] araligindaki asallarin carpimi P(n), merkezi binom katsayisi C(2n, n) ve 4^n,
log olceginde. Bolunebilirlik P(n) <= C(2n, n) verir, buyukluk C(2n, n) < 4^n.
Karsilastirmalar tam sayilarla yapilir (KS-09 ile ayni); cizim icin log alinir.
"""
from math import comb, log
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent
NMAX = 200
sieve = bytearray([1]) * (2 * NMAX + 1)
sieve[0] = sieve[1] = 0
for i in range(2, int((2 * NMAX) ** .5) + 1):
    if sieve[i]:
        sieve[i * i::i] = bytearray(len(sieve[i * i::i]))

ns, lp, lc, l4 = [], [], [], []
for n in range(1, NMAX + 1):
    P = 1
    for p in range(n + 1, 2 * n + 1):
        if sieve[p]:
            P *= p
    C = comb(2 * n, n)
    assert C % P == 0 and C < 4 ** n  # bolunebilirlik ve buyukluk, tam sayilarla
    ns.append(n); lp.append(log(P)); lc.append(log(C)); l4.append(n * log(4))

T = {"en": ("Divisibility against size", "n", "natural logarithm",
            "log of the product of the primes in (n, 2n]", "log C(2n, n)", "n log 4",
            "divisibility: P(n) divides C(2n, n)", "size: C(2n, n) < 4ⁿ"),
     "tr": ("Büyüklüğe karşı bölünebilirlik", "n", "doğal logaritma",
            "(n, 2n] aralığındaki asalların çarpımının logu", "log C(2n, n)", "n log 4",
            "bölünebilirlik: P(n), C(2n, n)'yi böler", "büyüklük: C(2n, n) < 4ⁿ")}

for lang, t in T.items():
    fig, ax = plt.subplots(figsize=(8, 4.6))
    ax.plot(ns, l4, color="#c0392b", lw=2, label=t[5])
    ax.plot(ns, lc, color="#1f5fa8", lw=2, label=t[4])
    ax.plot(ns, lp, color="#2e8b57", lw=1.6, label=t[3])
    ax.fill_between(ns, lp, lc, color="#2e8b57", alpha=.10)
    ax.fill_between(ns, lc, l4, color="#c0392b", alpha=.08)
    ax.annotate(t[6], xy=(150, (lp[149] + lc[149]) / 2), xytext=(25, 230), fontsize=10,
                arrowprops=dict(arrowstyle="->", color="#2e8b57"), color="#2e8b57")
    ax.annotate(t[7], xy=(120, (lc[119] + l4[119]) / 2), xytext=(20, 175), fontsize=10,
                arrowprops=dict(arrowstyle="->", color="#c0392b"), color="#c0392b")
    ax.set(title=t[0], xlabel=t[1], ylabel=t[2], xlim=(0, NMAX), ylim=(0, None))
    ax.legend(loc="lower right", fontsize=9.5)
    fig.tight_layout()
    fig.savefig(OUT / f"explainer-divisibility-{lang}.png", dpi=150, bbox_inches="tight")
    print("ok", lang)
