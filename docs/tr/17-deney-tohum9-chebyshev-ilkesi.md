# Deney — KS-09: Chebyshev ilkesi

2026-11-29 · **Bütün kapılar ve 5/5 hedef geçti.**

> [English](../en/17-experiment-seed9-chebyshev-principle.md)

[K] Tam tamsayı aritmetiği; hiçbir kontrolü kayan noktalı logaritma karara bağlamadı. Değişmez katmanın 4. fikrinin (boyut ile bölünebilirlik)
en küçük örneği. Asal sayı teoremi, RH ya da Lean ispatı sınanmadı.

## Ön kayıt

[Protokol](../../audit/ks09-protocol-2026-11-29.md), çalıştırmadan önce yazıldı. (n, 2n] aralığındaki her asal C(2n, n)'yi böler ve C(2n, n) < 4^n;
dolayısıyla P(n) = Π p < 4^n, yani θ(2n) − θ(n) < 2n log 2.

## Sonuç

| Kontrol | Sonuç |
|---|---|
| Kapı: C(10, 5) = 252, 7 ile bölünür | geçti |
| Kapı: Legendre formülü doğrudan sayımla aynı (n ≤ 60) | geçti |
| Bozuk kontrol A: (2n/3, n] asalları C(2n, n)'yi bölmez (n ≤ 2000) | tespit edildi |
| Bozuk kontrol B: yanlış sınır P(n) < 2^n bir yerde çöker | çöktü, ama **n = 1'de, eşitlik yüzünden** (2 < 2 yanlış) |
| n ≤ 2000: bölünebilirlik | geçti |
| n ≤ 2000: P(n) < 4^n ve P(n) ≤ C(2n, n) | geçti |
| n = 10⁴, 5·10⁴, 10⁵ (1.033, 4.459, 8.392 asal) | geçti |

**Zayıf nokta:** B kontrolü protokolün istediğini yaptı ama zayıf: ilk çöküş sınırın gerçekten aşıldığı bir yerde değil, n = 1'deki eşitlikte.
Daha güçlü bir kontrol (örneğin büyük n'de 2^n'in aşılması) protokolde yoktu; sonradan eklenmedi.

## Ne gösteriyor, ne göstermiyor

Bölünebilirlik (log'da toplam) ile boyut (log'da üst sınır) çatışınca asal toplamı yukarıdan sınırlanıyor: iki ispatın 4. fikrinin tek boyutlu,
kesin bir örneği. Bu bir üst sınırdır; hata terimi vermez. Kayıt: protokol `8ba5569f44f2`, betik `6228a38c13f2`, 2026-11-29T20:46:59 UTC.
[Kod](../../code/tohum9_chebyshev_ilkesi.py) · [Sonuç](../../audit/ks09-results/results.json)
