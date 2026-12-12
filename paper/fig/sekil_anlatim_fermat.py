"""Anlatim sayfasi: her asal icin ayri Fermat bolumu (Buium'un p-turevi).

q_p(i) = (i^(p-1) - 1)/p mod p, p ile bolunmeyen i icin. delta_p(i) = (i - i^p)/p = -i*q_p(i)
oldugundan (mod p) ayni bilgiyi tasir; tam sayi olarak delta_p(i) ~ i^p/p buyur, bu yuzden mod p
cizilir. Sol: i = 1..120, p = 3..400 isi haritasi, renk q_p(i)/p. Sag: i = 2 sutunu, p <= 4000;
q_p(2) = 0 olan Wieferich asallari 1093 ve 3511 isaretli. Kontrol: q_p(ab) = q_p(a) + q_p(b) (mod p).
"""
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent


def primes(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for k in range(2, int(n ** .5) + 1):
        if s[k]: s[k * k::k] = False
    return np.nonzero(s)[0]


def q(i, p):
    return ((pow(i, p - 1, p * p) - 1) // p) % p if i % p else None


for p in (5, 7, 101, 1093):
    for a in range(1, 40):
        for b in range(1, 40):
            if a % p and b % p:
                assert q(a * b, p) == (q(a, p) + q(b, p)) % p
assert q(2, 1093) == 0 and q(2, 3511) == 0

I, PS = 120, [int(p) for p in primes(400) if p > 2]
H = np.full((len(PS), I), np.nan)
for r, p in enumerate(PS):
    for i in range(1, I + 1):
        v = q(i, p)
        if v is not None: H[r, i - 1] = v / p
P2 = [int(p) for p in primes(4000) if p > 2]
C2 = [q(2, p) / p for p in P2]

T = {"en": ("One prime at a time: the Fermat quotient q_p(i) = (i^(p−1) − 1)/p mod p",
            "i", "prime p", "q_p(i) / p", "The column i = 2 for p ≤ 4000", "prime p", "q_p(2) / p",
            "Wieferich primes 1093, 3511 (q_p(2) = 0)"),
     "tr": ("Her seferinde tek asal: Fermat bölümü q_p(i) = (i^(p−1) − 1)/p mod p",
            "i", "asal p", "q_p(i) / p", "p ≤ 4000 için i = 2 sütunu", "asal p", "q_p(2) / p",
            "Wieferich asalları 1093, 3511 (q_p(2) = 0)")}
for lang, t in T.items():
    fig, (a, b) = plt.subplots(1, 2, figsize=(13, 4.8), gridspec_kw={"width_ratios": [1.25, 1]})
    im = a.imshow(H, aspect="auto", origin="lower", cmap="viridis", extent=[0.5, I + .5, 0, len(PS)], interpolation="nearest")
    ticks = [k for k, p in enumerate(PS) if p in (3, 53, 101, 151, 199, 251, 307, 353, 397)]
    a.set_yticks([k + .5 for k in ticks]); a.set_yticklabels([PS[k] for k in ticks])
    a.set(xlabel=t[1], ylabel=t[2]); fig.colorbar(im, ax=a, label=t[3], fraction=.04)
    b.scatter(P2, C2, s=3, color="#1f5fa8")
    w = [(p, 0) for p in (1093, 3511)]
    b.scatter(*zip(*w), s=40, color="#c0392b", zorder=3, label=t[7])
    b.set(title=t[4], xlabel=t[5], ylabel=t[6], ylim=(-0.03, 1.0)); b.legend(fontsize=8.5, loc="upper right")
    fig.suptitle(t[0], fontsize=12)
    fig.tight_layout()
    fig.savefig(OUT / f"explainer-fermat-quotient-{lang}.png", dpi=150, bbox_inches="tight")
    print("ok", lang)
