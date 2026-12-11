# Deney — KS-16: moiré bantları ve asal indisler

2026-12-11 · **Kapılar geçti; önkayıtlı (negatif) beklenti tuttu: bantlar r(s)'nin ötesinde bilgi taşımıyor.**

> [English](../en/24-experiment-seed16-moire-bands.md)

[K] Sonlu sayım, N = 20 000. Goldbach sınanmadı.

## Soru

01 §2'nin ekinde r = 1 + ε ile bozulan tablonun ızgaradan sapması hesaplanmıştı: ε(i + j − 1) + ε². Birinci mertebede bu, toplama tablosu. Çarpımın ızgaraya neredeyse düştüğü hücreler ters köşegen bantlar oluşturuyor (i + j = sabit, aralıkları 1/ε). Bu bantların asal indislerle kesişimi, Tohum 4'ün spektrumla okuyamadığı Goldbach lifini başka bir aletle okuyabilir mi?

[Tohum](12-lean-sonrasi-kiyas-tohumlari.md#abc-sonrası-ks-16) · [Protokol](../../audit/ks16-protocol-2026-12-11.md)

## Ön kayıt

**Beklenti negatifti.** Bant üyeliği yalnızca s = i + j'ye bağlı. Dolayısıyla bantlar üzerindeki asal çift sayısı, bant s değerlerindeki r(s)'lerin toplamı olmalı (G1). Ölçüm r(s)'nin örneklemesine iniyor. Sınanan, bu örneklemenin Hardy–Littlewood ana teriminin ötesinde bir şey taşıyıp taşımadığı.

İstatistik ρ(B) = Σ_{s∈B} (r(s) − HL(s)) / Σ_{s∈B} HL(s). Sıfır dağılımı, bant kümesinin 200 kaydırılmış kopyası (B + t, t çift, parite korunuyor). Bu kontrol KS-14a'daki hatadan ders alınarak kuruldu: kaydırma bant yerini gerçekten değiştiriyor, ama bant yapısını (genişlik, aralık, parite) koruyor.

## Sonuç

| Kontrol | Sonuç |
|---|---|
| G1: hücre hücre sayım = Σ_{s∈B} r(s) (N = 2000) | geçti |
| G2: FFT ile r(s) = kaba kuvvet (s ≤ 2000) | geçti |
| G3: doğrudan sapma = ε(i + j − 1) + ε² formülü | geçti |
| **P1:** beş ε'un hepsinde ρ, sıfır dağılımının [%1, %99] aralığında | **geçti** |

| ε | bant s sayısı | ρ | sıfır dağılımında yüzdelik | bantta ham asal çift payı | tüm tabloda |
|---|---|---|---|---|---|
| 0,01 | 797 | −0,0456 | %34 | 0,01567 | 0,01439 |
| 0,007 | 797 | −0,0443 | %17 | 0,01436 | 0,01439 |
| 0,00707107 | 797 | −0,0424 | %59 | 0,01439 | 0,01439 |
| 0,003 | 793 | −0,0424 | %55 | 0,01437 | 0,01439 |
| 0,0013 | 784 | −0,0432 | %21,5 | 0,01448 | 0,01439 |

Bütün ε'larda ρ yaklaşık −0,04. Bu, bantlara özgü değil: kullanılan HL yaklaşımının bu aralıktaki genel sapması. Kaydırılmış kopyalarda da aynı.

## Ne gösteriyor, ne göstermiyor

- [K] Moiré bantları asal çiftleri hakkında r(s)'nin ötesinde bilgi taşımıyor. Bant kalanı, beş ε'da da kaydırılmış kopyaların arasında kalıyor.
- [K] ε = 0,01'de bantlardaki ham asal çift payı %9 yüksek (0,01567 / 0,01439). Ama bu bir sinyal değil. Bantlar s ≈ 100k çevresine düşüyor, 100 = 2²·5² olduğu için bu s'lerde Hardy–Littlewood tekil serisi büyük. HL ile düzeltilince fark kayboluyor (yüzdelik %34). Yani bantlar sadece seçtikleri s'lerin aritmetiğini yansıtıyor.
- [K] Bu, Tohum 4'ün sonucunu başka bir aletle tekrarlıyor: toplama lifinin asal çift içeriği r(s) ve tekil seri tarafından tükeniyor. r → 1 limitinin verdiği yeni koordinat, toplama lifini görünür kılıyor, ama içine yeni bir bilgi katmıyor.
- [H] Bunun nedeni yapısal: bozulma ε(i + j − 1) yalnızca s'ye bağlı. Asallarla etkileşmesi için i ile j'ye ayrı ayrı (çarpımsal olarak) bağlı bir terim gerekir. Böyle bir terim ancak ε² ve daha yüksek mertebede çıkıyor, onun da yapısı sabit.
- Goldbach hakkında hiçbir şey söylemiyor.

## Önceki literatür

*Web taraması, 2026-12-11. Çoğu kaynağın yalnızca özeti ya da ikincil anlatımı okundu; tam metinler okunmadı.*

- **Toplam–çarpım olgusu:** Erdős ve Szemerédi, "On sums and products of integers" (1983, Turán anma cildi, 213–218). Sonlu bir A kümesinde A + A ile A·A'dan biri |A|^{1+δ} kadar büyük olmalı. Bir küme iki işlemde birden düzenli olamaz. [Wikipedia](https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93Szemer%C3%A9di_theorem) · [Nathanson 1997](https://www.ams.org/proc/1997-125-01/S0002-9939-97-03510-7/)
- **Goldbach lifi:** Hardy–Littlewood (1923) ana terimi ve tekil seri. KS-16'nın sonucu, toplama lifinin asal çift içeriğinin bu ana terim tarafından tükendiğini bir kez daha gösteriyor. Selberg'in parite problemi elek yöntemlerinin bu lifteki sınırını tanımlar (bu taramada ayrıca doğrulanmadı).
- **r → 1 bozulması:** Bozulmuş çarpım (i + ε)(j + ε) − ε, ötelemeyle sıradan çarpıma eşleniktir. Birinci mertebede beliren i + j terimi, halka kuramındaki "çember işlemi" x∘y = x + y + xy ile aynı yapıdadır (belge dışı, bu taramada doğrulanmadı). Sundaram'ın i + j + 2ij'si bunun ölçeklenmiş hali. Moiré bantlarının bu biçimde incelendiği bir kaynak bulunamadı.
- **01 §2 ekindeki kaydırılmış tablo:** İndirgenemez ama asal olmayan elemanlar ve tek olmayan çarpanlara ayırma, aritmetik kongrüans monoidlerinde iyi bilinir. Hilbert monoidi M₁,₄ = {1, 5, 9, 13, …}: 441 = 9·49 = 21·21. Bu monoidlerin hepsinde (M₁,₁ ve M₁,₂ dışında) ayrışma tek değildir. [OEIS: Hilbert asalları](https://oeis.org/wiki/S-primes) · [MathWorld](https://mathworld.wolfram.com/HilbertNumber.html) · [arXiv 1606.00376](https://arxiv.org/pdf/1606.00376). {N, N+1, …} yarı grubunun ayrıca incelendiği bir kaynak bu taramada bulunamadı.

Kayıt: protokol `c178dafbd6f2`, betik `09d42f201d24`, 2026-12-11T19:58:45 UTC. [Kod](../../code/tohum16_moire_bantlari.py) · [Sonuç](../../audit/ks16-results/results.json)
