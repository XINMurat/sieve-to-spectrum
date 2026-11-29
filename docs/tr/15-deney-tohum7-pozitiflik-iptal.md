# Deney — KS-07: pozitiflik ve iptal

> **Güncel durum (29 Kasım):** KS-05–08 serisi tamamlandı; dört deneyin özeti [16. yazıda](16-deney-tohum8-pencere-korlugu.md). Aşağıdaki "bekliyor" ifadeleri bu raporun yazıldığı anı kaydeder.

2026-11-29 · **14/14 tam sembolik kontrol ve dört araç kontrolü geçti.**

> [English](../en/15-experiment-seed7-positivity-cancellation.md)

[K] Sonuç, aşağıdaki cebirsel ifadelerin belirtilen koşullarda SymPy ile doğrulanmasıdır. Tarihsel Kıyas [S] kaydı korunur. Lean çekirdeği, gerçek L-fonksiyonu sıfırları veya RH doğrulanmadı; yeni teorem iddiası ve dış literatür taraması yoktur.

## Önce kayıt, sonra çalışma

[Protokol](../../audit/ks07-protocol-2026-11-29.md) çalıştırmadan önce kaydedildi. Kabul koşulu: 14 denetimin tamamında tam sembolik eşitlik veya sıfır olmayan çarpan sertifikası; kayan nokta toleransı yok. Önce bilinen sıfır/sıfır olmayan ifade ve kasıtlı yanlış işaret kontrolü çalıştı. Yanlışlıkla P−P yerine P+P yazılan ifade sıfır sayılmadı; rezidüsü 2c çıktı. Dört araç kontrolü geçtikten sonra hedefler çalıştırıldı.

## Aynı katkı: ağırlık neden önemli?

G herhangi bir gerçek değerli katkı olsun:

    1·G + 1·G = 2G
    1·G − 1·G = 0.

İkinci toplam, bileşeni bütünüyle gizler. İlk toplamın her noktada sıfırdan farklı olduğu söylenmez: G'nin kendisi sıfır olabilir.

P(s)=c/(s−ρ), c≠0 için, kutup dışındaki bölgede:

    P+P = 2c/(s−ρ),       P−P = 0.

Pozitif a,b ve aynı sıfır olmayan c rezidüsüyle toplamın rezidüsü (a+b)c≠0. c ayrıca pozitif gerçekse rezidü pozitiftir. Tam iptalden sonra sıfır fonksiyonuna giderilebilir uzatma mümkündür; bu, ilk ifadenin s=ρ'da tanımlı olduğu anlamına gelmez.

## Farklı kutuplar: karşı kontrol

c≠0 ve ρ₁≠ρ₂ altında:

    c/(s−ρ₁) − c/(s−ρ₂)
      = c(ρ₁−ρ₂)/((s−ρ₁)(s−ρ₂)).

Pay, ρ₁=ρ₂+d yazıldığında c·d olur; c,d≠0 olduğundan sıfır değildir. Dolayısıyla ifade özdeş olarak sıfırlanmaz. İki kutuptaki rezidüler sırasıyla c ve −c'dir. Ayrı rasyonel kontrol c=3,ρ₁=1,ρ₂=2,s=4 için −1/2 verdi.

Sınır kontrolleri de saklandı: c=0 veya ρ₁=ρ₂ olursa ifade kutup dışındaki tanım bölgesinde sıfırlanır. Bunlar yukarıdaki koşulları ihlal ettiği için karşıörnek değildir.

## Fazla güçlü çıkarımı kesen kontrol

**Pozitif ağırlıklar tek başına yeterli değildir.** Ağırlıkları 1 ve 1 olan iki katkının rezidüleri c ve −c ise:

    1·c/(s−ρ) + 1·(−c/(s−ρ)) = 0.

Burada katsayılar pozitiftir ama bileşenler zıt rezidülüdür. Bu yüzden “pozitif ağırlıklı her fonksiyon toplamında kutup kalır” iddiası geçersizdir. Aynı rezidü veya uygun işaret/çokluk yapısı gibi ek bilgi gerekir. Bu, yeni bir bulgu değil, kaynak yorumunun aşırı genellenmesini engelleyen klasik cebir kontrolüdür.

## Lean bağlantısının sınırı

CharFamily.a_pos, negatif ağırlıkları dışlar. KS-07'nin işaretli örneği bu koşulu kasıtlı kaldırır; geçerli bir CharFamily karşıörneği değildir. Pozitif ağırlık–çokluk yapısının gerçek analitik zincirde nasıl kullanıldığı ayrıca kaynak düzeyinde izlenmelidir. Bu çalışma, gerçek logaritmik türevlerin rezidülerini veya poleData/Landau ispatını denetlemedi. Soyut P'ler gerçek L-fonksiyonları diye sunulmuyor.

KS-05–07 tamamlandı. Sırada KS-08 pencere dışındaki körlük kontrolü var; bu turda çalıştırılmadı.

## Kayıtlar

- [Kod](../../code/tohum7_pozitiflik_iptal.py)
- [14 sonuç, koşullar, araç kontrolleri ve hash'ler](../../audit/ks07-results/results.json)

SymPy 1.14.0; çalıştırma zamanı ham kayıtta UTC. Kod/protokol hash'leri sonradan karşılaştırıldı. Ayrı bir çalışma kopyasında sonuç dosyası yokken:

```powershell
python code/tohum7_pozitiflik_iptal.py
```

Betik mevcut sonucu ezmez. Yazılımın sadeleştirme çıktısına ek olarak, sıfır olmayan çarpan gerekçeleri yukarıda açıkça yazıldı. Bağımsız ikinci cebir sistemi veya Lean ile tekrar doğrulama yapılmadı.
