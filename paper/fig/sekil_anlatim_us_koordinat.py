"""Anlatim sayfasi: ayni Fermat bolumu satiri iki dizilimde (p = 101).

Sol: i = 1..1600 sirayla, 40x40. Sag: i = 2^a 3^b, eksenler (a, b). q_p(ab) = q_p(a) + q_p(b) (mod p)
oldugundan sag panel a q_p(2) + b q_p(3) (mod p), yani mod p'de sarilan bir duzlem dalgasi.
"""
from pathlib import Path

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent
p = 101


def q(i):
    return ((pow(i, p - 1, p * p) - 1) // p) % p


L = np.array([q(i) / p if i % p else np.nan for i in range(1, 1601)]).reshape(40, 40)
R = np.array([[q(2 ** a * 3 ** b) / p for a in range(40)] for b in range(40)])
assert np.allclose(R, np.array([[(a * q(2) + b * q(3)) % p / p for a in range(40)] for b in range(40)]))
T = {"en": ("p = 101, in the usual order: i = 1…1600 (40 × 40)", "i mod 40", "⌊i / 40⌋",
            "p = 101, in exponent coordinates: i = 2^a · 3^b", "a (power of 2)", "b (power of 3)"),
     "tr": ("p = 101, olağan sırayla: i = 1…1600 (40 × 40)", "i mod 40", "⌊i / 40⌋",
            "p = 101, üs koordinatlarında: i = 2^a · 3^b", "a (2'nin üssü)", "b (3'ün üssü)")}
for lang, t in T.items():
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.8))
    a.imshow(L, origin="lower", cmap="viridis", interpolation="nearest")
    a.set(title=t[0], xlabel=t[1], ylabel=t[2])
    im = b.imshow(R, origin="lower", cmap="viridis", interpolation="nearest")
    b.set(title=t[3], xlabel=t[4], ylabel=t[5])
    for ax in (a, b): ax.title.set_fontsize(10)
    fig.colorbar(im, ax=[a, b], label="q_p(i) / p", fraction=.025)
    fig.savefig(OUT / f"explainer-exponent-coordinates-{lang}.png", dpi=150, bbox_inches="tight")
    print("ok", lang)
