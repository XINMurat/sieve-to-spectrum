"""KS-69'un sonucu: bir sonraki asalın yerini ne daraltıyor (audit/ks69-results, audit/ks68-results).

Üç panel:
  A  bir sonraki boşluğun belirsizliği (bit) ve her niteliğin ondan aldığı pay.
  B  sütun bilindikten sonra eklenen niteliklerin net kazancı, karıştırmaların yayılımı ve 0,0005 bitlik eşikle.
  C  aynı adımlar iki aletle: karıştırma bütün asallar arasında (KS-68) ve sütunun içinde (KS-69).

Sayılar sonuç dosyalarından okunur; burada hiçbir şey yeniden hesaplanmaz.
Çalıştırma: python paper/fig/sekil_ks69.py   ->   paper/fig/sekil-ks69-tr.png
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent.parent
OUT = Path(__file__).resolve().parent
INK, MUTED = "#1f2933", "#6b7785"
TABLE, TABLE2, NEIGH, NONE, CTRL, REST = "#5b84b1", "#8fb0d3", "#e0a458", "#d1495b", "#7fb685", "#e3e7eb"
FLOOR = 0.0005

r69 = {x["step"]: x for x in json.loads((ROOT / "audit/ks69-results/results.json").read_text(encoding="utf-8"))["rows"]}
r68 = {x["step"]: x for x in json.loads((ROOT / "audit/ks68-results/results.json").read_text(encoding="utf-8"))["rows"]}
tr = lambda v, n=4: f"{v:.{n}f}".replace(".", ",")


def frame(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#c9d1d9")
    ax.tick_params(colors=MUTED, labelsize=8.5)


fig = plt.figure(figsize=(16.5, 6.6), facecolor="white")
gs = fig.add_gridspec(1, 3, width_ratios=[0.8, 1.25, 1.0])

# A: belirsizliğin paylaşımı
ax = fig.add_subplot(gs[0])
total = r69["R30 over B0"]["h_base"]
parts = [("30'luk sütun", r69["R30 over B0"]["net"], TABLE), ("210'luk sütun", r69["R210 over R30"]["net"], TABLE2),
         ("önceki boşluk", r69["PG over R210"]["net"], NEIGH)]
bottom = 0.0
for name, val, col in parts:
    ax.bar([0], [val], bottom=[bottom], color=col, width=0.55, edgecolor="white", linewidth=1.2)
    y = bottom + val / 2 if val > 0.05 else bottom + val
    ax.annotate(f"{name}: {tr(val, 3 if val > 0.05 else 4)} bit", (0.28, y), xytext=(0.5, y + (0 if val > 0.05 else 0.16)),
                fontsize=9.5, color=INK, va="center", arrowprops=dict(arrowstyle="-", color=MUTED, linewidth=0.7))
    bottom += val
ax.bar([0], [total - bottom], bottom=[bottom], color=REST, width=0.55, edgecolor="white", linewidth=1.2)
ax.text(0, bottom + (total - bottom) / 2, f"kalan belirsizlik\n{tr(total - bottom, 2)} bit", ha="center", va="center", fontsize=10, color=INK)
ax.set_xlim(-0.45, 1.6); ax.set_ylim(0, total * 1.03); ax.set_xticks([])
ax.set_ylabel("bir sonraki boşluğun belirsizliği (bit)", color=INK)
frame(ax); ax.spines["bottom"].set_visible(False)
ax.set_title("A.  Belirsizliği ne alıyor", fontsize=12, color=INK)
ax.text(0.5, -0.07, f"toplam {tr(total, 2)} bit  ·  7·10⁷ ile 9·10⁷ arası asallar\nperiyodik olmayan dört nitelik çubukta görünmüyor: payları yok",
        transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")

# B: sütundan sonra eklenenler
ax = fig.add_subplot(gs[1])
rows = [("önceki boşluk", "PG over R210", NEIGH), ("Fermat bölümü, taban 2", "F2 over R210", NONE), ("Fermat bölümü, taban 3", "F3 over R210", NONE),
        ("Fermat, ikisi birlikte", "F2+F3 over R210", NONE), ("2 küp mü", "C2 over R210", NONE), ("3 küp mü", "C3 over R210", NONE),
        ("küp, ikisi birlikte", "C2+C3 over R210", NONE), ("kontrol: boş nitelik", "tied empty over R210", CTRL),
        ("kontrol: dikilmiş sinyal (küp yapısında)", "tied planted over R210", CTRL), ("kontrol: dikilmiş sinyal", "planted over R210", CTRL)]
ys = list(range(len(rows)))[::-1]
ax.axvspan(-FLOOR, FLOOR, color="#f0f2f5", zorder=0)
ax.axvline(0, color=INK, linewidth=0.8, zorder=1)
ax.axvline(FLOOR, color=MUTED, linewidth=0.9, linestyle="--", zorder=1)
for y, (name, key, col) in zip(ys, rows):
    x = r69[key]
    ax.errorbar([x["net"]], [y], xerr=[[2 * x["null_sd"]], [2 * x["null_sd"]]], fmt="o", color=col, markersize=7, capsize=3, linewidth=1.3,
                markerfacecolor=col if x["shows_gain"] else "white", markeredgewidth=1.5, zorder=3)
    ax.text(x["net"] + 2 * x["null_sd"] + 0.00035, y, tr(x["net"], 5) if abs(x["net"]) < 0.001 else tr(x["net"]), fontsize=8.5, color=INK, va="center")
ax.set_yticks(ys); ax.set_yticklabels([n for n, _, _ in rows], fontsize=9.5, color=INK)
ax.set_xlim(-0.0027, 0.0082); ax.set_ylim(-0.7, len(rows) - 0.3)
ax.text(FLOOR + 0.00008, len(rows) - 0.42, "eşik: 0,0005 bit", fontsize=8.5, color=MUTED, va="center")
ax.set_xlabel("net kazanç (bit), 210'luk sütunun üstüne", color=INK)
frame(ax)
ax.set_title("B.  Sütun bilindikten sonra eklenenler", fontsize=12, color=INK)
ax.text(0.5, -0.13, "dolu nokta: kazanç gösteriyor  ·  boş nokta: göstermiyor  ·  çubuk: karıştırmaların ±2 standart sapması\n"
        "kırmızı: hiçbir sütunun belirlemediği nitelikler  ·  yeşil: aletin kontrolleri", transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")

# C: iki alet
ax = fig.add_subplot(gs[2])
pairs = [("önceki boşluk", "PG over R210", NEIGH), ("2 küp mü", "C2 over R210", NONE), ("3 küp mü", "C3 over R210", NONE),
         ("Fermat, taban 2", "F2 over R210", NONE), ("dikilmiş sinyal", "planted over R210", CTRL)]
w = 0.38
for i, (name, key, col) in enumerate(pairs):
    a, b = max(r68[key]["net"], 1e-5), max(r69[key]["net"], 1e-5)
    ax.bar([i - w / 2], [a], width=w, color=col, alpha=0.4, edgecolor="white")
    ax.bar([i + w / 2], [b], width=w, color=col, edgecolor="white")
    ax.text(i - w / 2 - 0.04, a * 1.25, tr(r68[key]["net"]), ha="right" if i == len(pairs) - 1 else "center", fontsize=8, color=INK)
    ax.text(i + w / 2 + 0.04, b * 1.25 if b > 1e-5 else 1.5e-5, tr(r69[key]["net"], 5 if abs(r69[key]["net"]) < 0.001 else 4),
            ha="left" if i == len(pairs) - 1 else "center", fontsize=8, color=INK)
ax.axhline(FLOOR, color=MUTED, linewidth=0.9, linestyle="--")
ax.text(len(pairs) - 0.45, FLOOR * 1.18, "eşik", fontsize=8.5, color=MUTED, ha="right")
ax.set_yscale("log"); ax.set_ylim(1e-5, 0.4); ax.set_xlim(-0.6, len(pairs) - 0.2)
ax.set_xticks(range(len(pairs))); ax.set_xticklabels([n for n, _, _ in pairs], fontsize=8.8, color=INK, rotation=18, ha="right")
ax.set_ylabel("net kazanç (bit, logaritmik)", color=INK)
frame(ax)
ax.set_title("C.  Aynı adımlar, iki alet", fontsize=12, color=INK)
ax.text(0.5, -0.2, "soluk: KS-68, karıştırma bütün asallar arasında\nkoyu: KS-69, karıştırma sütunun içinde\n"
        "(aralıklar farklı; sıfırın altındakiler tabana çizildi)\ngerçek sinyal değişmiyor, sahte kazanç kayboluyor",
        transform=ax.transAxes, fontsize=8.8, color=INK, ha="center", va="top")

fig.subplots_adjust(left=0.05, right=0.985, top=0.93, bottom=0.24, wspace=0.42)
out = OUT / "sekil-ks69-tr.png"
fig.savefig(out, dpi=140, facecolor="white")
print(out.name)
