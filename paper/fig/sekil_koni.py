"""Asallar konilerin arasındaki boşluklar olarak (audit/kiyas-2026-12-14-toplam-yigini.md, Y8).

Üç panel:
  A  her kaynağın konisi katlarıdır: k·p noktası p kaynağının ışınında, k yüksekliğinde. Hiçbir ışının
     değmediği sütunlar asallardır, ve her biri yeni bir ışın başlatır.
  B  kaynak eklendikçe konilerin örttüğü oran (10⁶'ya kadar sayılarak) ve Π(1 − 1/p) çarpımı.
  C  bölünebilirlik sırası: bir sayının geçmişi bölenleri. Asal, geçmişinde yalnız 1 olan sayıdır.

Çalıştırma: python paper/fig/sekil_koni.py   ->   paper/fig/sekil-koni-tr.png
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent
X = 50                                     # A paneli: sayı doğrusunun ucu
NBIG = 10 ** 6                             # B paneli
TOP = 30                                   # C paneli: 1…30
INK, MUTED = "#1f2933", "#6b7785"
PRIME, INNER, PAST = "#d1495b", "#5b84b1", "#e0a458"
RAYS = {2: "#5b84b1", 3: "#7fb685", 5: "#e0a458", 7: "#9b72b0"}


def is_prime(c):
    return c > 1 and all(c % k for k in range(2, int(c ** 0.5) + 1))


def factors(n):
    out, p = [], 2
    while n > 1:
        while n % p == 0:
            out.append(p); n //= p
        p += 1
    return out


fig = plt.figure(figsize=(16.5, 6.4), facecolor="white")

# A: yelpaze
ax = fig.add_subplot(1, 3, 1)
for c in range(2, X + 1):                  # örtülen ve örtülmeyen sütunlar
    ax.axvline(c, color=PRIME if is_prime(c) else "#eef1f4", linewidth=1.1 if is_prime(c) else 0.8, alpha=0.55 if is_prime(c) else 1, zorder=0)
for p, col in RAYS.items():
    ax.plot([0, X], [0, X / p], color=col, linewidth=1.0, alpha=0.75, zorder=1)
    ks = range(2, X // p + 1)
    ax.plot([k * p for k in ks], list(ks), "o", color=col, markersize=4.6, markeredgecolor="white", markeredgewidth=0.4, zorder=3)
    ax.plot([p], [1], "o", color=PRIME, markersize=6.5, markeredgecolor="white", markeredgewidth=0.6, zorder=4)   # kaynağın kendisi
    ax.text(X + 0.6, X / p, f"p = {p}", color=col, fontsize=8.5, va="center")
for c in range(11, X + 1):                 # kendi ışını çizilmemiş asallar
    if is_prime(c):
        ax.plot([c], [1], "o", color=PRIME, markersize=5, markeredgecolor="white", markeredgewidth=0.5, zorder=4)
ax.axhline(1, color=MUTED, linewidth=0.6, linestyle=":", zorder=0)
ax.text(X + 0.6, 1, "k = 1", color=MUTED, fontsize=8, va="center")
ax.set_xlim(0, X + 5.5); ax.set_ylim(0, X / 2 + 1)
ax.set_xticks([c for c in range(2, X + 1) if is_prime(c)])
ax.tick_params(axis="x", colors=PRIME, labelsize=7); ax.tick_params(axis="y", colors=MUTED, labelsize=8)
ax.set_xlabel("sayı  (işaretliler: hiçbir ışının değmediği sütunlar)", color=INK); ax.set_ylabel("k  (kaynağın kaçıncı katı)", color=INK)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
for s in ("left", "bottom"):
    ax.spines[s].set_color("#c9d1d9")
ax.set_title("A.  Her kaynağın konisi: katları", fontsize=11.5, color=INK)
ax.text(0.5, -0.17, "nokta: k·p, k ≥ 2 (örtülen sayı)  ·  kırmızı sütun: örtülmeyen, yani asal\nher kırmızı nokta bir sonraki ışının kaynağı (ilk dördü çizildi)",
        transform=ax.transAxes, fontsize=8.5, color=INK, ha="center", va="top")

# B: örtülen oran
ax = fig.add_subplot(1, 3, 2)
cov = bytearray(NBIG + 1); count = 0; xs, ys, prod, ps = [], [], [], 1.0
n = 2
while n * n <= NBIG:
    if not cov[n]:                         # örtülmemiş nokta: yeni kaynak
        for m in range(2 * n, NBIG + 1, n):
            if not cov[m]:
                cov[m] = 1; count += 1
        ps *= 1 - 1 / n
        xs.append(len(xs) + 1); ys.append(count / (NBIG - 1)); prod.append(1 - ps)
    n += 1
ax.plot(xs, prod, color=MUTED, linewidth=1.2, linestyle="--", label="1 − Π(1 − 1/p)")
ax.plot(xs, ys, color=INNER, linewidth=2.0, label="sayılan oran (10⁶'ya kadar)")
for k in (1, 2, 4, 10, 168):
    ax.plot([k], [ys[k - 1]], "o", color=INNER, markersize=5.5, markeredgecolor="white", markeredgewidth=0.6)
    ax.annotate(f"%{100 * ys[k - 1]:.1f}".replace(".", ","), (k, ys[k - 1]), textcoords="offset points", xytext=(6, -11), fontsize=8.5, color=INK)
ax.set_xscale("log"); ax.set_xlim(0.9, 220); ax.set_ylim(0.45, 1.0)
ax.set_xticks([1, 2, 4, 10, 25, 168]); ax.set_xticklabels(["1", "2", "4", "10", "25", "168"]); ax.minorticks_off()
ax.tick_params(colors=MUTED, labelsize=8)
ax.set_xlabel("kaynak sayısı (logaritmik)", color=INK); ax.set_ylabel("konilerin örttüğü oran", color=INK)
ax.legend(frameon=False, fontsize=8.5, loc="lower right")
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
for s in ("left", "bottom"):
    ax.spines[s].set_color("#c9d1d9")
ax.set_title("B.  Kaynak eklendikçe koniler genişliyor", fontsize=11.5, color=INK)
left = NBIG - 1 - count
ax.text(0.5, -0.17, f"168 kaynak (1000'in altındaki asallar) 10⁶'nın %{100 * ys[-1]:.1f}'sini örtüyor\nörtülmeyen {left:,} nokta: 10⁶'ya kadarki asallar".replace(",", " ").replace(".", ","),
        transform=ax.transAxes, fontsize=8.5, color=INK, ha="center", va="top")

# C: bölünebilirlik sırası
ax = fig.add_subplot(1, 3, 3)
levels = {}
for c in range(1, TOP + 1):
    levels.setdefault(len(factors(c)), []).append(c)
pos = {}
for lv, items in levels.items():
    for i, c in enumerate(items):
        pos[c] = ((i + 0.5) / len(items), lv)
FOCUS = 30
past = {d for d in range(1, FOCUS + 1) if FOCUS % d == 0}
for c in range(2, TOP + 1):
    for p in set(factors(c)):
        a, b = pos[c // p], pos[c]
        on = c in past and c // p in past
        ax.plot([a[0], b[0]], [a[1], b[1]], color=PAST if on else "#d5dbe1", linewidth=1.8 if on else 0.6, zorder=2 if on else 1)
for c, (x, y) in pos.items():
    col = PAST if c in past and c not in (1,) and not is_prime(c) else PRIME if is_prime(c) else "#ffffff" if c == 1 else INNER
    ring = PAST if c in past else "white"
    ax.plot([x], [y], "o", color=col, markersize=15, markeredgecolor=ring if c != 1 else INK, markeredgewidth=1.8 if c in past else 0.8, zorder=3)
    ax.text(x, y, str(c), fontsize=7.5, color=INK if c == 1 else "white", ha="center", va="center", zorder=4)
ax.set_xlim(-0.03, 1.03); ax.set_ylim(-0.45, max(levels) + 0.5)
ax.set_yticks(sorted(levels)); ax.set_yticklabels([f"{lv} asal çarpan" if lv else "1" for lv in sorted(levels)])
ax.set_xticks([]); ax.tick_params(axis="y", colors=MUTED, labelsize=8, length=0)
for s in ax.spines.values():
    s.set_visible(False)
ax.set_title("C.  Bölünebilirlik sırası: bir sayının geçmişi bölenleri", fontsize=11.5, color=INK)
ax.text(0.5, -0.17, f"çizgi: bir asalla çarpma  ·  sarı: {FOCUS}'un geçmişi (bölenleri)\nkırmızı: asallar, altlarında yalnız 1 var",
        transform=ax.transAxes, fontsize=8.5, color=INK, ha="center", va="top")

fig.subplots_adjust(left=0.045, right=0.99, top=0.93, bottom=0.2, wspace=0.2)
out = OUT / "sekil-koni-tr.png"
fig.savefig(out, dpi=150, facecolor="white")
print(out.name)
