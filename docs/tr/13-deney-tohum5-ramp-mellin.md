# Deney — KS-05: sonlu ramp toplamının Mellin dönüşümü

> **Güncel durum (29 Kasım):** KS-05–08 serisi tamamlandı; dört deneyin özeti [16. yazıda](16-deney-tohum8-pencere-korlugu.md). Aşağıdaki "bekliyor" ifadeleri bu raporun yazıldığı anı kaydeder.

2026-11-29 · **Sonuç: kayıtlı sonlu hesap ve kontrol ölçütleri geçti.**

> [English](../en/13-experiment-seed5-ramp-mellin.md)

Bu sonuç [K] **sayısal iç tutarlılık** kapsamındadır. Kıyas tohumunun tarihsel [S] kaydı değiştirilmedi; yeni teorem, RH/GRH doğrulaması veya bağımsız Lean çekirdek denetimi değildir. Dış literatür taraması yapılmadı; özgünlük iddiası yoktur.

## Önce kayıt, sonra kalibrasyon, sonra deney

[Protokol](../../audit/ks05-protocol-2026-11-29.md) kalibrasyon ve hedef hesaplarından önce yazıldı. Ayrı kalibrasyon n=3, s=3 ve 3+i üzerinde 40/60 basamakta yapıldı. En büyük hata 8,97×10⁻⁴⁴ çıktı; önceden belirlenen kural toleransı 10⁻³⁰ olarak kilitledi. Hedef sonuçlar görüldükten sonra ölçüt değiştirilmedi.

Hedefler: N=32; modül 1 ve modül 5'in dört karakteri; s=2,2+i. Modül 5'te üreteç 2, karakter değerleri tam dördüncü birim köklerden kuruldu. 10 birleşim 40 ve 60 basamakta çalıştırıldı. Modül 5'in aşikâr karakteri burada yalnız **ham ramp** toplamının denetimidir; gerçek CharFamily.adm koşulunu sağladığı ileri sürülmez.

## Ne hesaplandı?

    I_N(s,χ) = ∫₁∞ [Σ_{n≤N} Λ(n)χ(n)max(y/n−1,0)] y^(−s−1)dy
    D_N(s,χ) = [Σ_{n≤N} Λ(n)χ(n)n^(−s)] / [s(s−1)]

İntegral, t=1/y dönüşümüyle [0,1] aralığına taşındı; t=1/n kırılma noktalarında bölünüp sayısal hesaplandı. İntegratörün içinde tek-rampa kapalı dönüşümü kullanılmadı; ramp toplamı doğrudan hesaplandı. Referans bağımsız hesap yoluyla sonlu Dirichlet toplamıdır. İki yol aynı matematiksel katsayıları ve mpmath aritmetiğini paylaşır; tamamen bağımsız yazılım doğrulaması değildir.

Λ(1)=0, Λ(4)=Λ(8)=log 2, Λ(6)=0 ve modül 5 karakterlerinin çarpımsallığı ayrıca kontrol edildi. n=0 açıkça dışlandı.

## Sonuçlar

| Kontrol | Sonuç |
|---|---|
| Sonlu integral–kapalı toplam | 10/10 birleşim, her iki hassasiyette geçti |
| En büyük mutlak fark | 1,6043×10⁻⁴² |
| 40→60 basamak sonuç değişimi | En fazla 1,0903×10⁻⁴² |
| Tek-rampa kontrolleri (n=1,2,4; s=2,2+i) | 6/6, her iki hassasiyette geçti |
| Λ yerine log n (yalnız integral tarafında) | 10/10 yanlış kontrol ayrıldı |
| χ yerine χ², modül 5 j=1,2,3 | 6/6 yanlış kontrol ayrıldı |
| χ² değişiminin etkisiz olduğu aşikâr karakterler | 4/4 eşitlik kontrolü geçti |
| En küçük yanlış-kontrol farkı | 0,0033774; kayıtlı 10⁻⁸ ayrım eşiğinin üstünde |

Hatalı kontrol iki tarafa birden uygulanmadı: o durumda farklı katsayılarla aynı doğrusal özdeşlik yine tutardı ve araç hatayı yakalayamazdı. Böylece kontrol, doğru hedef katsayılarına duyarlılığı sınadı.

## Kesme hatası ayrı bir sonuçtur

Modül 1'de sonlu toplam, −ζ′(s)/(ζ(s)s(s−1)) ile ayrıca karşılaştırıldı. Re s=2 için Λ(n)≤log n ve N≥3 olduğundan:

    |kuyruk| ≤ (log N+1)/(N |s(s−1)|).

Bu sınır, azalan log x/x² fonksiyonunun N'den sonsuza integralinden gelir. Hesapta sonsuz seriyi sonluymuş gibi kabul etmiyoruz.

| s | N | Gözlenen hata | Üst sınır |
|---|---|---|---|
| 2 | 32 | 0.01443774 | 0.06977712 |
| 2 | 64 | 0.00779117 | 0.04030377 |
| 2 | 128 | 0.003880566 | 0.02285949 |
| 2+i | 32 | 0.006473579 | 0.04413093 |
| 2+i | 64 | 0.003484889 | 0.02549034 |
| 2+i | 128 | 0.00173592 | 0.01445761 |


Altı hata da kendi analitik üst sınırının altında. Gözlenen küçülme yalnız bu altı hesabın sonucudur; genel monotonluk kabul ölçütü değildi. 10⁻⁴² düzeyindeki integral uyuşması, 10⁻²–10⁻³ düzeyindeki seri kesme hatasına uygulanamaz.

## Projeye katkısı ve sınır

Tohum 3'ten Λχ ağırlıklı yumuşatılmış toplama ve onun Mellin çekirdeğine geçiş, bu sonlu örneklerde sayısal olarak tutarlı. Asal kuvvetlerinin ağırlığı ve karakter seçimi ölçümde gerçekten fark yaratıyor. Bunun öğretici değeri, frekans okumaya ek bir analitik dönüşüm yolunu görünür kılmasıdır; okur öğrenme başarısı ölçülmedi.

Gchi düzeltmeleri, modül 5 için sonsuz L-serisi kuyrukları, kritik şeride analitik devam, Landau ölçütü, VWin/Host veya RH test edilmedi. Sıradaki öneri KS-06'nın sentetik frekans–büyüme kontrolüdür; bu turda çalıştırılmadı. KS-07/08 de bekliyor.

## Yeniden üretme ve kayıtlar

- [Kod](../../code/tohum5_ramp_mellin.py)
- [Kalibrasyon ve kilitli tolerans](../../audit/ks05-results/calibration.json)
- [Bütün ham sonuçlar ve kaynak/kod/protokol SHA-256 değerleri](../../audit/ks05-results/results.json)

Boş audit/ks05-results dizini olan ayrı bir çalışma kopyasında sırayla:

```powershell
python code/tohum5_ramp_mellin.py calibrate
python code/tohum5_ramp_mellin.py run
```

Betik mevcut kayıtları ezmeyi reddeder; eski sonuçlar korunmalıdır. Sonuç kaydı yerel riemann-lean kaynaklarının hash'ini de aldığı için bu kaynaklar bulunmalıdır. Kodda yol `C:/TRAE/riemann-lean/lean/src/...` olarak sabit yazılıdır; başka bir makinede bu satır kendi kopyanıza göre değiştirilmelidir. Satır değişince betiğin SHA-256'sı da değişir, bu yüzden yeni çalışma kendi kalibrasyonunu yeniden üretir; kayıtlı sonuçlar özgün betiğe aittir. mpmath 1.3.0 kullanıldı. Yerel tarih 29 Kasım 2026; ham kayıtta zaman UTC'dir.
