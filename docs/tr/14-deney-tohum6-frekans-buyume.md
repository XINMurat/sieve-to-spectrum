# Deney — KS-06: frekans ile büyüme üssünü ayırmak

> **Güncel durum (29 Kasım):** KS-05–08 serisi tamamlandı; dört deneyin özeti [16. yazıda](16-deney-tohum8-pencere-korlugu.md). Aşağıdaki "bekliyor" ifadeleri bu raporun yazıldığı anı kaydeder.

2026-11-29 · **48/48 hedef örnek ve 16/16 grup kontrolü geçti.**

> [English](../en/14-experiment-seed6-frequency-growth.md)

[K] Buradaki sonuç, kayıtlı sentetik sinyal ailesinde ölçülen sayısal tutarlılıktır. Tarihsel Kıyas [S] kaydı korunur. Gerçek asal veri, çoklu frekans, L-fonksiyonları veya RH hakkında sonuç değildir; dış literatür taranmadı, özgünlük iddiası yoktur.

## Soru ve önkayıt

Aynı frekansta farklı büyüme üsleri, ayrı bir zarf ölçümüyle ayırt edilebilir mi? [Protokol](../../audit/ks06-protocol-2026-11-29.md), kalibrasyondan ve hedef sonuçlardan önce yazıldı. Kalibrasyon β=0,2/0,6, γ=12/18, u∈[0,6] üzerinde sekiz örnekti. Hedefler farklıydı: β=0,3/0,5/0,7, γ=14/21; u∈[2,8] ve [8,14], her pencerede 2048 eşit aralıklı örnek (sağ uç hariç).

Üretilen sinyal exp(β(u−orta))cos(γu). Ortayı çıkarmak yalnız genel genliği değiştirir; ölçüm yöntemleri bu genliği bilinmeyen kabul eder. 12 gürültüsüz örneğe ek olarak üç sabit tohumla (1729,1730,1731), sinyal RMS'inin %1'i standart sapmalı toplamsal Gauss gürültüsü kullanıldı: 36 gürültülü örnek. Aynı tohumun karşılaştırmalarda paylaşılması eşleştirilmiş tasarımdır; bütün örnekler bağımsız tekrar sayılmaz.

## Üç ölçüm

1. **FFT tepesi:** ortalama çıkarma, Hann penceresi, sekiz kat sıfır ekleme ve log-genlik üzerinden parabolik tepe kestirimi; arama aralığı γ∈[8,28]. Sıfır ekleme yeni veri üretmez.
2. **Zarf büyümesi:** sekiz eşit blokta, FFT'nin bulduğu frekansla cos/sin/sabit uyumu; blok genliklerinin logaritmasının blok merkezlerine göre eğimi β tahminidir. Bu ayrı bir büyüme istatistiğidir; FFT'den bağımsız bir frekans ölçeri değildir.
3. **Tam sinyal uyumu:** β ve γ için doğrusal olmayan en küçük kareler; genlik, faz ve sabit terim her adımda doğrusal çözülür. Başlangıç FFT/zarf çıktısıdır. Gerçek β/γ tahminciye verilmez. Aynı 2048 gözlem kullanılır, fakat daha fazla hesap ve model yapısı vardır; kapasite/performans üstünlüğü iddiası yoktur.

## Sonuçlar ve önceden sabit eşikler

| Ölçüm | Kabul eşiği | Temiz 12 örnekte en büyük hata | Gürültülü 36 örnekte en büyük hata |
|---|---:|---:|---:|
| FFT γ | 0,10 | 0,00010894 | 0,00146325 |
| Zarf β | 0,03 | 0,00178569 | 0,00376407 |
| Tam uyum β | 0,01 | 1,11×10⁻¹⁶ | 0,00040979 |
| Tam uyum γ | 0,02 | 3,55×10⁻¹⁵ | 0,00059724 |

Bütün optimizasyonlar başarı durumu döndürdü. Hedeflerden önce kalibrasyonun 8/8 örneği de aynı eşikleri geçti; eşikler sonuçtan sonra gevşetilmedi.

Her γ/pencere/gürültü grubu içinde β=0,3→0,5→0,7 tarandı. 16 grubun tamamında:

- FFT tepesi yayılımı ≤0,10: ölçülen en büyük yayılım **0,00082576**.
- Zarf tahminleri doğru sırada ve komşu farkları ≥0,10: ölçülen en küçük fark **0,19824711**.

## Ölçüm aracının karşı kontrolleri

Kalibrasyon sinyali β=0,6,γ=18 üzerinde:

- Genliği 7 ile çarpma: β/γ tahminlerinde en büyük değişim 3,33×10⁻¹⁶ (eşik 10⁻⁷).
- β'yi 0,6'dan 0,2'ye indirme: zarf tahmini 0,39994395 değişti; FFT tepesi yalnız 0,00003188 değişti.
- γ'yı 18'den 12'ye indirme: FFT tepesi 6,00018266 değişti.
- Kasıtlı bozuk β=0 ölçeri: kalibrasyonun 8/8 örneğinde reddedildi.

Bu kontroller aracın ilgili değişkenlere duyarlılığını sınar. Üretim ailesini tam bilen modelin gürültüsüz veriye neredeyse tam uyması beklenen bir öz-kontroldür; bağımsız bilimsel keşif değildir.

![48 hedef örneğin tamamı](../../audit/ks06-results/frequency-growth.png)

Sol panel aynı γ için FFT frekans hatasını; sağ panel β'nin ayrı zarf ölçümünü gösterir. Noktalar üst üste gelebilir; hiçbir hedef örnek elenmedi.

## Merdiven ve Lean bağlantısı

[H] Deney, önceki theta körlüğü gözlemini daha dar ve doğru bir dile taşır: **yalnız tepe konumuna bakmak, burada büyüme üssünü ölçen işlem değildir.** FFT'nin tüm spektrumunun β hakkında hiçbir bilgi taşımadığı söylenemez; zarf, genişlik ve diğer spektral özellikler bu iddiada kapsam dışıdır.

Lean tarafındaki Gm büyüme sınırı ile bir FFT tepesinin farklı bilgi türleri olduğu böylece öğretici bir modelle görülebilir. Burada kullanılan zarf kestirimi, gerçek Gm'nin tek taraflı üst sınırını veya sınırsız ölçekte büyümesini kanıtlamaz. Çok modlu sinyaller, faz iptalleri, kısa gözlem aralıkları ve daha yüksek gürültü yeni, ayrı önkayıtlar gerektirir. Gerçek asal veriye bu turda geçilmedi.

KS-05 ve KS-06 tamamlandı; KS-07 (pozitiflik/iptal) ve KS-08 (pencere dışı körlük) bekliyor.

## Kayıtlar ve yeniden üretme

- [Kod](../../code/tohum6_frekans_buyume.py)
- [Kalibrasyon](../../audit/ks06-results/calibration.json)
- [48 örnek, 16 grup ve SHA-256 kayıtları](../../audit/ks06-results/results.json)

Boş audit/ks06-results dizini olan ayrı çalışma kopyasında:

```powershell
python code/tohum6_frekans_buyume.py calibrate
python code/tohum6_frekans_buyume.py run
```

Mevcut kayıtlar ezilmez. NumPy 2.4.4, SciPy 1.18.0; ham zaman damgaları UTC. Kod/protokol hash'leri sonuçla tekrar karşılaştırıldı. Grafik bütün hedef kayıtlarından üretilip görsel olarak kontrol edildi; kabul kararında kullanılmadı.
