# Deney — KS-11: kazanç ve maliyet dengesi

2026-11-29 · **Bütün kapılar ve 4/4 hedef geçti.**

> [English](../en/19-experiment-seed11-gain-cost.md)

[K] mpmath, 50 basamak. Bir karikatür: R(m) = (m^k + x)/(m x), kazanç m ile doğrusal, maliyet m^k. İspatın hata terimi değildir.

## Ön kayıt

[Protokol](../../audit/ks11-protocol-2026-11-29.md). Öngörü: log R*'ın log x'e eğimi −1/k; k = 2'de −1/2. Toleranslar koşmadan önce yazıldı.
(12. yazıdaki tohum kaydı bu üssü ilk yazımda yanlış vermişti, x^(1/k − 1); yayımlanmadan önce düzeltildi.)

## Sonuç

| Kontrol | Sonuç |
|---|---|
| Kapı: k = 2, x = 100 için m* = 10, R* = 0,2 | geçti |
| Kapı: sayısal küçültücü kapalı formla aynı (göreli hata 2,9·10⁻²⁶) | geçti |
| Bozuk kontrol: kazanç √m | eğim k = 2'de −0,25, k = 3'te −0,1667: −1/k'dan ayrıldı |
| Eğim, k = 2 | −0,5 |
| Eğim, k = 3 | −0,3333… |
| m*/√x sabit (k = 2) | göreli yayılma 5·10⁻²⁶ |
| m tamsayı, k = 2 | eğim −0,500003 |

## Ne gösteriyor, ne göstermiyor

½ üssü bu modelde kazancın doğrusal, maliyetin karesel büyümesinden geliyor; maliyet m³ olsaydı üs −1/3, kazanç √m olsaydı −1/4 olurdu.
Bu, 5. fikrin "neden ½" sorusuna yön verir. İspatın gerçek ölçekleri ve hata terimleri modelde yok. Kayıt: protokol `43383d2b8754`, betik
`f53da17d71ce`, 2026-11-29T20:47:41 UTC. [Kod](../../code/tohum11_kazanc_maliyet.py) · [Sonuç](../../audit/ks11-results/results.json)
