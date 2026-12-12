"""Makale Sekil 14 / anlatim Sekil K: uzak kol, Z ve F2[t] yan yana (KS-37)."""
import sys
from math import log
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))
from tohum36_s_birim_sayim import count, rad  # noqa: E402
from tohum37_f2_uzak_kol import solve, IRR  # noqa: E402

Z, _ = count([2, 3, 5, 7], 10**10); F, _ = solve(IRR, 24)
assert len(Z) == 63 and sum(x["primitive"] for x in F) == 28
assert all(x["q"] < 1 for x in F if x["primitive"])
T = {"en": ("ℤ, {2, 3, 5, 7}, z ≤ 10¹⁰", "𝔽₂[t], {t, t+1, t²+t+1, t³+t+1}, deg ≤ 24", "abc quality",
            "primitive (derivative not zero)", "Frobenius copies (squares)", "quality 1"),
     "tr": ("ℤ, {2, 3, 5, 7}, z ≤ 10¹⁰", "𝔽₂[t], {t, t+1, t²+t+1, t³+t+1}, derece ≤ 24", "abc kalitesi",
            "ilkel (türev sıfır değil)", "Frobenius kopyaları (kareler)", "kalite 1")}
for lang, t in T.items():
    fig, ax = plt.subplots(1, 2, figsize=(12.5, 5), sharey=True)
    ax[0].scatter([log(y / x) for x, y, z in Z], [log(z) / log(rad(x * y * z)) for x, y, z in Z], s=22, color="#1f5fa8")
    ax[0].set(title=t[0], xlabel="h = log(y/x)", ylabel=t[2])
    for pr, col, lab in ((True, "#1f5fa8", t[3]), (False, "#bbbbbb", t[4])):
        xs = [x for x in F if x["primitive"] == pr]
        ax[1].scatter([x["h"] * log(2) for x in xs], [x["q"] for x in xs], s=22, color=col, label=lab)
    ax[1].set(title=t[1], xlabel="h = (deg b − deg a)·log 2")
    for a in ax: a.axhline(1, color="#c0392b", lw=1, ls="--", label=t[5])
    ax[1].legend(fontsize=8)
    fig.tight_layout(); fig.savefig(Path(__file__).resolve().parent / f"explainer-far-branch-z-f2-{lang}.png", dpi=150)
    print("ok", lang)
