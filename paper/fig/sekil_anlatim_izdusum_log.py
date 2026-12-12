"""Anlatim sayfasi, Sekil H: x/z yatayda, log z dikeyde ({2, 3}).

Her ortak carpansiz x + y = z ailesi (1+1=2, 1+2=3, 1+3=4, 1+8=9) icin g = 2^u 3^v kopyalari
(u < 14, v < 9): yatay konum x/z ve y/z (g'den bagimsiz), dikey konum log(gz). Toplama yatayda
birkac sabit sutun; carpma dikeyde log g kadar oteleme, degerler yukari dogru sikisiyor.
"""
from math import log
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent
PRIM = [(1, 1, 2), (1, 2, 3), (1, 3, 4), (1, 8, 9)]
COLS = ["#c0392b", "#1f5fa8", "#2e8b57", "#8e44ad"]
G = [2 ** u * 3 ** v for u in range(14) for v in range(9)]
T = {"en": ("{2, 3}: the type of sum across, the scale up", "x / z  (addition: which type of sum)",
            "log z  (multiplication: the scale of the common factor)"),
     "tr": ("{2, 3}: yatayda toplamın türü, dikeyde ölçek", "x / z  (toplama: hangi tür toplam)",
            "log z  (çarpma: ortak çarpanın ölçeği)")}
for lang, t in T.items():
    fig, ax = plt.subplots(figsize=(8.5, 5.6))
    for c, (x, y, z) in zip(COLS, PRIM):
        for r in sorted({x / z, y / z}):
            ax.scatter([r] * len(G), [log(z * g) for g in G], s=6, color=c)
        ax.scatter([], [], s=25, color=c, label=f"{x} + {y} = {z}")
    ax.set(title=t[0], xlabel=t[1], ylabel=t[2], xlim=(0, 1), ylim=(0, 15.5))
    ax.title.set_fontsize(11)
    ax.legend(fontsize=9, loc="upper center", ncol=4, framealpha=1)
    fig.tight_layout()
    fig.savefig(OUT / f"explainer-projective-log-{lang}.png", dpi=150, bbox_inches="tight")
    print("ok", lang)
