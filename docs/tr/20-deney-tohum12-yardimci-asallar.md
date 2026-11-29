# Deney — KS-12: Tohum 3'ün karakterleri ve ispatın yardımcı asalları

2026-11-29 · **Bütün kapılar ve 5/5 hedef geçti.** 11. yazının 26 Kasım'dan beri koşulmamış önerisi.

> [English](../en/20-experiment-seed12-auxiliary-primes.md)

[K] Tam tamsayı aritmetiği. Yalnız kalan sınıfı aritmetiği: `PairGood`'un analitik koşulları, sıfırsız kutular, RH ya da Lean ispatı sınanmadı.

## Ön kayıt

[Protokol](../../audit/ks12-protocol-2026-11-29.md). İki bölüm: özgün sürümün asal çiftleri (q ≡ 3 mod 8, d ≡ 7 mod 16, q | d + 1) ve kısa
sürümün tek asalı (d ≡ q₀/2 − 1 mod q₀).

## Sonuç

| Kontrol | Sonuç |
|---|---|
| Kapı: Euler ölçütü = Jacobi algoritması (d < 2000); Möbius iki tanımla aynı; (3, 7) için φ = 12 karakter | geçti |
| A2: d ≤ 3000 için koşulları sağlayan çiftler | 43 çift (ilkleri (3, 23), (3, 71), (19, 151)) |
| A1: her çiftte H'de aşikâr tam 4 karakter; asıl çift, (·/q) tek, (·/d) tek, çarpım çift | 43/43 |
| B1: q₀ = 18480, d ≡ 9239, d < 10⁷: d ≡ 7 mod 8 ve (p/d) = 1, p ∈ {2, 3, 5, 7, 11} | 159/159 asal |
| B2: q₀ = 36960, d ≡ 18479 | 97/97 asal |
| B0 kontrol: komşu sınıf d ≡ 9241 bu özelliği taşımamalı | 173/173 asalda taşımadı |

**Betimsel (eşik yok, sınama değil):** X = 10⁵ için Möbius ağırlıklı toplamlar M_χ(X) = Σ μ(n) χ(n); √X ≈ 316.

| (q, d) | M_(·/q) | M_(·/d) | M_(·/q)(·/d) | M asıl (qd'ye asal) |
|---|---|---|---|---|
| (3, 23) | -90 | 58 | -115 | -85 |
| (3, 71) | -90 | 3 | -178 | -66 |
| (19, 151) | -226 | 237 | 120 | -66 |

## Ne gösteriyor, ne göstermiyor

- Özgün sürümün çifti, yardımcı alt grup aracılığıyla tam olarak Tohum 3'ün nesnesine, dört karakterlik küçük bir aileye iniyor; pariteleri q ≡ d ≡ 3 (mod 4)
  koşulundan belirleniyor.
- Kısa sürümün `chiK_eq_one_of_dvd` iddiası (q₀'ı bölen her asal K = ℚ(√−d)'de ayrışır) 256 asal d için sayısal olarak doğrulandı; komşu sınıf kontrolü tutmadı.
  Bu bir kaynak iddiasının küçük sayısal sınaması, ispatı değil.
- Möbius toplamları √X mertebesinde; bu bir gözlem, hiçbir hipotez sınanmadı.

Kayıt: protokol `321f3970456a`, betik `313f220366e7`, 2026-11-29T20:49:57 UTC. [Kod](../../code/tohum12_yardimci_asallar.py) · [Sonuç](../../audit/ks12-results/results.json)
