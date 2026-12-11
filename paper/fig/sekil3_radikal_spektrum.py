"""Şekil 3 / Figure 3: Σ rad(n) hata teriminin spektrumu (10³–10⁸) ve aritmetiksiz kopyalar (10³–10⁷).
KS-14c ile aynı boru hattı: code/tohum14c_radikal_spektrum_kontrol.py."""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))
from tohum14c_radikal_spektrum_kontrol import NBIG, NSMALL, TARGETS, S_at, grid, sieve_rad  # noqa: E402

OUT = Path(__file__).resolve().parent


def amplitude(U, y):
    e = np.exp(-U / 4)
    A = np.stack([np.ones_like(U), e, U * e], axis=1)
    y = y - A @ np.linalg.lstsq(A, y, rcond=None)[0]
    F = np.abs(np.fft.rfft(y * np.hanning(len(y)), 2**18))
    om = 2 * np.pi * np.fft.rfftfreq(2**18, U[1] - U[0])
    m = (om >= 2) & (om <= 20)
    return om[m], F[m] / F[m].max()


rad, primes = sieve_rad(NBIG)
pf = primes.astype(np.float64)
C = float(np.exp(np.sum(np.log1p(-1 / (pf * (pf + 1))))))
del primes, pf
U, X = grid(1e3, NBIG)
om, F = amplitude(U, (S_at(rad, X) - C * X.astype(np.float64) ** 2 / 2) / X**1.25)
n = np.arange(NSMALL + 1, dtype=np.float64)
g = rad[: NSMALL + 1].astype(np.float64) / np.maximum(n, 1)
del rad
rng = np.random.default_rng(1)
U7, X7 = grid(1e3, NSMALL)
nulls = []
for _ in range(3):
    gp = g[1:].copy(); rng.shuffle(gp)
    f = np.concatenate([[0.0], n[1:] * gp])
    nulls.append(amplitude(U7, (np.cumsum(f)[X7] - C * X7.astype(np.float64) ** 2 / 2) / X7**1.25))

T = {"en": ("Error term of Σ rad(n), 10³ ≤ x ≤ 10⁸: spectrum in u = log x", "Three copies with the arithmetic removed (rad(n)/n shuffled), 10³ ≤ x ≤ 10⁷",
            "angular frequency ω", "relative amplitude", "copy"),
     "tr": ("Σ rad(n) hata teriminin spektrumu, 10³ ≤ x ≤ 10⁸ (u = log x'te)", "Aritmetiği silinmiş üç kopya (rad(n)/n karıştırıldı), 10³ ≤ x ≤ 10⁷",
            "açısal frekans ω", "göreli genlik", "kopya")}
SUB = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")
for lang, t in T.items():
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(8.5, 7.5), sharex=True)
    for a in (a1, a2):
        for k, tg in enumerate(TARGETS[:6], 1):
            a.axvline(tg, color="#c0392b", lw=1, ls="--", zorder=0)
    for k, tg in enumerate(TARGETS[:6], 1):
        a1.text(tg, 1.07, f"γ{k}/2".translate(SUB), ha="center", fontsize=9, color="#c0392b")
    a1.plot(om, F, color="#1f5fa8", lw=1.3)
    a1.set_ylim(0, 1.17); a1.set_ylabel(t[3], fontsize=11); a1.set_title(t[0], fontsize=12, pad=18)
    for (o, f), c in zip(nulls, ("#7f8c8d", "#a569bd", "#d4ac0d")):
        a2.plot(o, f, color=c, lw=1.1)
    a2.set_ylim(0, 1.05); a2.set_ylabel(t[3], fontsize=11); a2.set_xlabel(t[2], fontsize=11); a2.set_title(t[1], fontsize=12)
    fig.tight_layout()
    fig.savefig(OUT / f"figure3-{lang}.png", dpi=150); plt.close(fig)
    print("ok", lang)
