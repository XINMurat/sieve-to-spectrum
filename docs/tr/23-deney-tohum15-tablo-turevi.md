# Deney — KS-15: tablo türevi ve toplamsallık kusuru

2026-12-11 · **Dört kapı ve üç hedefin üçü geçti.**

> [English](../en/23-experiment-seed15-table-derivative.md)

[K] Sonlu sayım, c ≤ 10⁴; tam tamsayı aritmetiği. ℤ'deki abc sınanmadı.

## Soru

Mason–Stothers ispatı türevin iki özelliğini birlikte kullanır: Leibniz kuralı ve toplamsallık. Çarpım tablosu Leibniz türevlerini kendiliğinden verir: D(n) = n·Σ e_p c_p. Bunların tam sayı değerli olanı aritmetik türevdir (c_p = 1/p, p′ = 1). Bu deney, ℤ'de bu türevin ispat adımını ne kadar taklit ettiğini ölçüyor.

Aralarında asal bir a + b = c üçlüsü için:
- toplamsallık kusuru Δ = c′ − a′ − b′;
- Wronskianlar W_ab = a′b − ab′ ve W_ac = a′c − ac′; cebirsel olarak W_ab − W_ac = a·Δ;
- kuvvetli kısım P(x) = x / rad(x).

Polinomlarda Δ = 0, dolayısıyla W_ab = W_ac ve P(a)P(b)P(c) Wronskian'ı böler. İspatın bütün gücü buradan gelir. ℤ'de P(a) | a′ hâlâ doğru, yani P(a)P(b) | W_ab kendiliğinden geliyor. Ama P(c) | W_ab'yi zorlayan bir şey yok. Yakalama oranı (P(c) > 1 için): κ = log ebob(W_ab, P(c)) / log P(c).

[Tohum](12-lean-sonrasi-kiyas-tohumlari.md#abc-sonrası-ks-15) · [Protokol](../../audit/ks15-protocol-2026-12-11.md)

## Sonuç

| Kontrol | Sonuç |
|---|---|
| G1: P(n) \| n′, n ≤ 10⁴ | geçti |
| G2: Leibniz (mn)′ = m′n + mn′ | geçti |
| G3: W_ab − W_ac = a·Δ (15,2 milyon üçlü) | geçti |
| G4 pozitif kontrol, 𝔽₂[t] (derece ≤ 8): κ_F = 1 | 24.124 / 24.124 üçlüde 1 |
| **T1:** Δ ≠ 0 payı ≥ %99,9 | **%99,993, geçti** (1138 üçlüde Δ = 0) |
| **T2:** P(c) > 1 olan üçlülerde medyan κ < 0,5 | **0,0, geçti** (4,48 milyon üçlü) |
| **T3:** göreli kusur ρ = \|Δ\| / (\|a′\| + \|b′\| + \|c′\|) medyanı q > 1,2'de daha düşük | **0,620 < 0,757, geçti** |

**Betimsel:**
- P(c) > 1 olan üçlülerde κ = 1 payı %22,6, κ = 0 payı %61,0.
- q > 1,2 olan 22 üçlünün 21'inde P(c) > 1. Bunların yalnızca ikisinde κ = 1: (1, 8, 9) ve (1, 512, 513). On ikisinde κ = 0.
- En yüksek kaliteli üçlü 1 + 4374 = 4375'te (q = 1,568) κ = 0: c = 5⁴·7'nin kuvvetli kısmı 5³ Wronskian'a hiç girmiyor.

## Ne gösteriyor, ne göstermiyor

- [K] Eğri tarafında ölçü aleti Mason'ın yapısını eksiksiz görüyor: 24.124 üçlünün hepsinde κ_F = 1. ℤ tarafında aynı ölçüm medyan κ = 0 veriyor. Fark aletten değil, ortamdan geliyor.
- [K] Tablo türevi Leibniz kuralıyla a ile b'nin kuvvetli kısımlarını yakalıyor. c'nin kuvvetli kısmını kaçırıyor, ve kaçırdığı miktar tam olarak a·Δ kadar: W_ab − W_ac = a·Δ. Toplamsallık neredeyse hiç tutmuyor (%99,993'te Δ ≠ 0).
- [K] Mason'ın adımı ℤ'de, yüksek kaliteli üçlülerde, tam gerektiği yerde kırılıyor. Bu üçlülerde c'nin kuvvetli kısmı büyük, ama çoğunlukla hiç yakalanmıyor.
- [H] T3 geçti: yüksek kaliteli üçlülerde göreli kusur daha küçük. Ama bu yalnızca 22 üçlüye dayanıyor ve anlamlılık sınaması yapılmadı. Kuvvetli sayıların türevi kendi büyüklüklerine oranla büyük; ρ'nun düşmesi bundan da gelebilir.
- [S] Engelin adresi: tablonun verdiği her türev Leibniz'i sağlıyor, hiçbiri toplamsal değil (ℤ'de toplamsal ve Leibniz olan tek türev sıfır). Wronskian'daki eksik miktar a·Δ, yani "toplama ile çarpmanın aynı koordinatta köşegenleşmemesinin" ölçülebilir hali. Mutlak bir taban (mutlak shtuka hayali) bu terimi sıfırlayan bir türev vaat ediyor.
- ℤ'deki abc hakkında hiçbir şey söylemiyor. Tek bir türev (c_p = 1/p) sınandı.

## Önceki literatür

*Web taraması, 2026-12-11. Çoğu kaynağın yalnızca özeti ya da ikincil anlatımı okundu; tam metinler okunmadı.*

- **Aritmetik türev:** Barbeau (1961, *Canad. Math. Bull.*); Ufnarovski ve Åhlander, "How to Differentiate a Number" (*J. Integer Seq.* 6, 2003, makale 03.3.4). İkincisi türevi ikiz asal, asal üçlüleri ve Goldbach sanılarına bağlıyor. [JIS](https://cs.uwaterloo.ca/journals/JIS/VOL6/Ufnarovski/ufnarovski.html)
- **En yakın çalışma: Pasten (2022).** "Arithmetic derivatives through geometry of numbers" (*Canad. Math. Bull.* 65, 906–923; [arXiv 2106.16165](https://arxiv.org/abs/2106.16165)). Pasten, ℤ üzerinde Leibniz kuralına uyan ve **seçilmiş bir a + b = c denklemi üzerinde toplamsal olan** aritmetik türevler kuruyor. Bunların varlığını sayıların geometrisiyle koşulsuz gösteriyor. Ana sonucu: **yeterince küçük türevlerin varlığı abc sanısına denk.** Bu, Vojta'nın 1980'lerde önerdiği fonksiyon cismi türevleri ile sayıların geometrisi arasındaki analojinin açık bir örneği.
- **KS-15 ile ilişkisi:** KS-15 tek ve sabit bir türev (aritmetik türev) aldı ve toplamsallık kusuru a·Δ'nın Mason adımını ℤ'de bozduğunu ölçtü. Pasten tam bu kusuru ortadan kaldırmak için her denkleme özgü bir türev kuruyor; zorluk türevin büyüklüğüne taşınıyor. Yani KS-15'in sorusu ("tablo türevi Mason adımını ne kadar taklit eder") bilinen bir programın saf, sabit türevli hali. κ ölçümünün kendisinin yayımlanmış bir karşılığı bu taramada bulunamadı; yeni bir teorem sayılmaz.
- **Pasten türevlerinin hesabı: Laniewski–Müller (2026).** "Pasten's arithmetic derivatives and the decomposition into gains" ([arXiv 2610.26490](https://arxiv.org/abs/2610.26490), hakemsiz). Beş yüksek kaliteli üçlü için en küçük normlu bağımsız türevleri kaba kuvvetle buluyor ve sertifikalıyor: 1 + 80 = 81 için 4, 3 + 125 = 128 için 6, 1 + 2400 = 2401 için 20, 1 + 4374 = 4375 için 23, Reyssat üçlüsü için 601. Beşini de `code/pasten_turev.py` ile bağımsız olarak yeniden ürettik. Notun vardığı yer: türevlerin büyüklüğü D_ψ her zaman c/rad(abc)'yi aşıyor, dolayısıyla eşitsizlik tek başına kaliteyi sınırlamıyor; ek bir üst sınır gerekiyor. Daha çok üçlü üzerinde sistematik bir hesap ya da açık bir problem önermiyor.
- **p-türevleri:** Buium, *Arithmetic Differential Equations* (AMS Math. Surveys and Monographs 118, 2005). Türevin yerini Fermat bölümü δ(x) = (x − xᵖ)/p alıyor. [AMS](https://bookstore.ams.org/SURV/118)

Kayıt: protokol `2534e9d78855`, betik `1f167f0d1075`, 2026-12-11T19:31:37 UTC. [Kod](../../code/tohum15_tablo_turevi.py) · [Sonuç](../../audit/ks15-results/results.json)
