---
layout: paper
lang: tr
other: ../en/explainer.html
title: "Çarpım tablosu asallar hakkında ne söylüyor"
description: "Çarpım Tablosunun İki Lifi makalesinin okuyucu anlatımı: sorular, rozetler, yol ve fikirler."
---

# Çarpım tablosu asallar hakkında ne söylüyor

*Okuyucu anlatımı. Asıl metin: [Çarpım Tablosunun İki Lifi](iki-lif.html). Bu sayfa bir ispat değildir ve yeni bir sonuç iddia etmez; her adım, söylediği şeyin ne türden bir bilgi olduğunu bir rozetle belirtir.*

## Bu sayfayı okumanın iki yolu

**Hızlı yol:** en alttaki "Yol ve üzerindeki altı fikir" tablosunu okuyun, sonra "Kendinizi sınayın" sorularına bakın. On dakika.

**Yavaş yol:** adımları sırayla okuyun. Her adım bir soruyla başlar, küçük bir örnekle devam eder, ve makalenin hangi bölümünde ayrıntının bulunduğunu söyler.

## Başlamadan önce: üç kavram

**1 · Çarpım tablosu.** Satırlara ve sütunlara 1, 2, 3, … yazın, (i, j) hücresine ij koyun. Her öğrencinin bildiği tablo. Bütün yazı bu tek nesne hakkında.

**2 · İki lif.** Aynı değeri taşıyan hücreler bir *çarpma lifi* oluşturur: ij = 12 olan hücreler (1, 12), (2, 6), (3, 4), (4, 3), (6, 2), (12, 1). Aynı ters köşegendeki hücreler bir *toplama lifi* oluşturur: i + j = 14 olan hücreler. Tamsayıların iki işlemi, tablodaki iki eğri ailesi.

**3 · Logaritma.** log(ij) = log i + log j. Satırları ve sütunları logaritmik konumlara yerleştirirseniz çarpma lifleri düz çizgilere, çarpım tablosu bir toplama tablosuna dönüşür. Ama o zaman toplama lifleri bükülür. Hiçbir koordinat iki işlemi birden öteleme yapmaz; yazının tamamı bu cümlenin sonuçları. (Eğri olarak iki lif de düzleştirilebilir, (i + j, ij) koordinat alınarak; ama o zaman hücreler bir ızgara olmaktan çıkar ve bükülme hangi noktaların var olduğunda yeniden ortaya çıkar.)

![Şekil 1b (makaleden)](../fig/figure1b-tr.png)

*Şekil 1b (makaleden). Logaritmik koordinatlarda tablo: kırmızı çarpma lifi ij = 12 düz bir çizgi, mavi toplama lifi i + j = 14 bükülmüş.*

![Şekil A](../fig/explainer-three-coordinates-tr.png)

*Şekil A. Aynı tablo üç koordinatta. Normal: ızgara düzenli, toplama lifi düz. Logaritmik: çarpma lifi düz, toplama lifi bükülüyor ve ızgara sıkışıyor. (s, n) = (i + j, ij) koordinatında iki lif de düz, ama hücreler artık bir ızgara oluşturmuyor: köşegen s² = 4n parabolüne katlanıyor, toplama lifi boyunca bir adım n'yi bulunulan yere göre +11, +9, +7, … kadar değiştiriyor. Bükülme eğrilerden noktalara taşındı.*

## Rozetler nasıl okunur

- <span class="badge thm">teorem</span> Kanıtlanmış, kaynaklı bir sonuç. Makalede kaynağı verilmiştir.
- <span class="badge calc">hesap</span> Bu depoda önkayıtla yapılmış bir hesap (KS-xx). Sonlu bir aralıkta ne görüldüğünü söyler, kanıt değildir.
- <span class="badge heur">sezgi</span> Bir sezgi ya da sezgisel bir türetme. Yön gösterir, kanıtlamaz.
- <span class="badge conj">sanı</span> Açık bir problem. Doğru olduğu düşünülür, kanıtı yoktur.
- <span class="badge ex">örnek</span> Bu sayfa için seçilmiş küçük bir örnek; makalenin iddiası değil.

## 1 · Asallar tabloda nerede?

<span class="badge ex">örnek</span> <span class="badge thm">teorem</span>

İlk satırı ve ilk sütunu silin; 1 artık çarpan olamaz. 2'den 16'ya kadar kalan tabloda 12 dört kez görünür (2·6, 3·4, 4·3, 6·2). 7 hiç görünmez. Bir sayının bu tabloda hiç görünmemesi, iki çarpana ayrılamaması demek: **asallar tablonun boşluklarıdır.** Eratosthenes eleği de tam olarak budur: her i'nin katlarını silmek, tablonun i. satırını silmektir.

![Şekil 1 (makaleden)](../fig/figure1-tr.png)

*Şekil 1 (makaleden). 2'den 16'ya tablo: kırmızı hücreler 12'nin çarpma lifi, mavi hücreler i + j = 14 toplama lifi, yeşil eğri ij = 30 hiperbolü. Alttaki şerit, tabloda hiç görünmeyen sayıları, yani asalları gösteriyor.*

Ayrıntı: makale §1 ve §2 (Sundaram eleği; indirgenemez ile asal arasındaki fark).

## 2 · Bir sayı aynı anda ne kadar küçük ve ne kadar bölünebilir olabilir?

<span class="badge ex">örnek</span> <span class="badge thm">teorem</span> <span class="badge calc">hesap</span>

2'ye, 3'e ve 5'e bölünen sıfırdan farklı bir sayı en az 30'dur. Genel olarak, N'yi farklı p₁, …, p_k asalları bölüyorsa p₁⋯p_k ≤ \|N\|; logaritma alınca

log p₁ + … + log p_k ≤ log \|N\|.

Sol taraf *bölünebilirlik*, yani çarpma lifi; sağ taraf *büyüklük*, yani N'nin doğru üzerindeki yeri. İki tür bilgi karşılaşıyor. Erdős'ün biçimiyle: (n, 2n] aralığındaki her asal C(2n, n)'yi böler ve C(2n, n) < 4ⁿ; dolayısıyla o asalların log toplamı n log 4'ten küçük. Bu, Chebyshev'in asallar için üst sınırının çekirdeği. Depoda KS-09, bunu n ≤ 2000 için tam sayılarla kontrol etti.

![Şekil B](../fig/explainer-divisibility-tr.png)

*Şekil B. Yeşil: (n, 2n] aralığındaki asalların çarpımının logu. Mavi: log C(2n, n). Kırmızı: n log 4. Yeşilin maviyi aşmaması bölünebilirlikten, mavinin kırmızıyı aşmaması büyüklükten geliyor; ikisi birlikte asallara bir üst sınır koyuyor. Karşılaştırmalar tam sayılarla yapıldı. `paper/fig/sekil_anlatim_bolunebilirlik.py` ile üretildi.*

Ayrıntı: makale §6, "Büyüklüğe karşı bölünebilirlik".

## 3 · Lifleri saymak asalları nasıl verir?

<span class="badge thm">teorem</span>

Tablo bir sayıyı *tekrarıyla* sayar: 12, kaç böleni varsa o kadar kez görünür. Asallar ise "bir kez say" sorusunun cevabı. Tekrarla saymaktan bir kez saymaya geçmenin aracı Möbius tersi; onun bir sonucu Λ = μ ∗ log özdeşliği, ve Euler çarpımı:

ζ(s) = Σ n⁻ˢ = ∏ₚ (1 − p⁻ˢ)⁻¹.

Sol taraf bütün tabloyu, sağ taraf yalnızca boşlukları kullanıyor. Asal sayılar kuramının analitik kısmı bu eşitliğin iki yanı arasında gidip geliyor.

Ayrıntı: makale §3.

## 4 · ζ'nin sıfırları tablodan nasıl okunur?

<span class="badge thm">teorem</span> <span class="badge calc">hesap</span>

Asal sayımının hatasını, ψ(x) − x'i, √x'e bölüp u = log x değişkeninde Fourier dönüşümünden geçirin. Tepeler 14,13; 21,02; 25,01; … konumlarında çıkar: ζ'nin sıfırlarının sanal kısımları (makalede Şekil 2). Bunun nedeni açık formül: hata terimi, her sıfır çifti için bir dalganın toplamı.

![Şekil 2 (makaleden)](../fig/figure2-tr.png)

*Şekil 2 (makaleden). Üstte (ψ(x) − x)/√x, altta onun u = log x'teki spektrumu. Kesikli çizgiler ζ'nin ilk on sıfırı; tepeler onların üzerine düşüyor.*

Ama spektrum bir şeyi göstermez: sıfırların gerçel kısmını. Riemann hipotezi <span class="badge conj">sanı</span> her sıfır için gerçel kısmın ½ olduğunu söyler; aynı veriyi √x yerine x^0,3 ya da x^0,9'a bölmek tepeleri kaydırmıyor. Ölçüm frekansı okur, genliğin üssünü okumaz.

Ayrıntı: makale §3 ve §4 (radikal ortalaması aynı sıfırları yarı yükseklikte taşıyor, Şekil 3).

## 5 · Toplama lifi neden zor?

<span class="badge thm">teorem</span> <span class="badge heur">sezgi</span> <span class="badge conj">sanı</span> <span class="badge calc">hesap</span>

Goldbach sorusu, s = i + j toplama lifinde iki koordinatı da asal olan bir hücre olup olmadığını soruyor <span class="badge conj">sanı</span>. Hardy–Littlewood formülü bu hücrelerin sayısını iyi tahmin ediyor <span class="badge heur">sezgi</span>; 20 000'e kadar oranın ortancası 0,955 (Şekil 4). Ama tahmin bir ispat değil: elek yöntemleri parite engeline çarpıyor, Selberg'in örnekleriyle desteklenen bir ilke <span class="badge heur">sezgi</span>, ve Chen'in teoremi "bir asal artı en fazla iki asalın çarpımı"nda duruyor.

![Şekil 4 (makaleden)](../fig/figure4-tr.png)

*Şekil 4 (makaleden). (a) Goldbach sayısı: kuyruklu yıldız. (b) Hardy–Littlewood tahminine bölününce tek bir yatay bant. (c) Satırlar 1 + η'dan başlayınca ortaya çıkan ters köşegen bantlar (aşağıda adım 8).*

Sıfırlar toplama lifinde de var, en belirgin olarak ortalamada: Fujii, Riemann hipotezi altında, Goldbach sayısının *ortalamasının* sıfırlar üzerinden bir terim taşıdığını gösterdi <span class="badge thm">teorem</span>. log p · log q ile ağırlıklandırınca noktasal kalan da onları gösteriyor, ama daha zayıf: yalnızca asal sayma fonksiyonu ψ üzerinden, ve aralık büyüdükçe daha az belirgin (KS-24) <span class="badge calc">hesap</span>.

Ayrıntı: makale §5.

## 6 · İki lif tek bir üçlüde karşılaşınca

<span class="badge conj">sanı</span> <span class="badge thm">teorem</span> <span class="badge calc">hesap</span>

a + b = c, a, b, c aralarında asal. Toplama c'yi belirliyor; çarpma tarafı ise rad(abc), yani abc'yi bölen asalların çarpımı. abc sanısı c'nin rad(abc)'yi ancak biraz aşabileceğini söylüyor <span class="badge conj">sanı</span>. Polinomlarda aynı ifade bir teorem (Mason–Stothers) <span class="badge thm">teorem</span>, ve ispatı birkaç satır: polinomun türevini kullanıyor. Tamsayılarda böyle bir türev yok; ℤ üzerinde toplamsal olan sıfırdan farklı bir Leibniz türevi bulunmuyor. Kalite hesabı: 15 milyon üçlüde en yüksek değer 1,568 <span class="badge calc">hesap</span>.

![Şekil 5 (makaleden)](../fig/figure5-tr.png)

*Şekil 5 (makaleden). Kalite dağılımı: solda tamsayı üçlüleri, sağda 𝔽₂[t] polinom üçlüleri. Türevleri birden sıfır olmayan polinom üçlülerinde kalite 1'in altında kalıyor (Mason–Stothers); sağdaki yüksek değerler, türevi sıfır olan ve teoremin koşulu dışında kalan kare üçlüler. Tamsayılarda 1'i aşan birkaç üçlü var.*

Ayrıntı: makale §6 (Şekil 5; Pasten'in üçlüye göre seçilen türevleri).

## 7 · Neden: eksik boyut

<span class="badge thm">teorem</span> <span class="badge heur">sezgi</span>

Sonlu cisimler üzerindeki eğrilerde Riemann hipotezinin karşılığı bir teorem (Weil). İspat C × C yüzeyinde iki ayrı yön kullanıyor. ℤ için aynı çarpım Spec ℤ ×_ℤ Spec ℤ = Spec ℤ: ikinci boyut çöküyor. Tamsayıların iki işlemi tek bir doğru üzerinde yaşıyor; fonksiyon cisimlerinde iki koordinat olabiliyorlar. "Tek elemanlı cisim" programları bu eksik boyutu arıyor <span class="badge heur">sezgi</span>.

Ayrıntı: makale §7.

## 8 · 1'in çevresinde ve merdivenin üstünde

<span class="badge thm">teorem</span> <span class="badge heur">sezgi</span> <span class="badge calc">hesap</span>

1'e yakın sayılarda çarpma toplamaya dönüşür: (1 + ηx)(1 + ηy) = 1 + η(x + y) + η²xy. Logaritmanın yerel hali; tablonun satırlarını 1 + η'dan başlatınca ters köşegen bantlar çıkıyor (Şekil 4c). Özdeşlik temel; bantların Hardy–Littlewood'un ötesinde bilgi taşımadığı bir kontrol (KS-16) <span class="badge calc">hesap</span>.

Merdivenin üst basamaklarında: ζ'nin sıfırlarının çift korelasyonu rastgele matrislerinkine benziyor. Form faktörünün rampasını asallar tek tek veriyor (Montgomery, Riemann hipotezi altında) <span class="badge thm">RH altında teorem</span>; platosunu Hardy–Littlewood asal çiftleri veriyor (Bogomolny–Keating) <span class="badge heur">sezgi</span>. 22 491 sıfırla gösterildi (Şekil 6) <span class="badge calc">hesap</span>.

![Şekil 6 (makaleden)](../fig/figure6-tr.png)

*Şekil 6 (makaleden). (a) 22 491 sıfırın çift korelasyonu, GUE eğrisini izliyor. (b) Form faktörü: rampa asallardan, plato asal çiftlerinden.*

Ayrıntı: makale §5 ve §8.

## 9 · Bükülme nereye gidiyor

<span class="badge thm">teorem</span> <span class="badge calc">hesap</span> <span class="badge heur">sezgi</span>

Bu adım yukarıdaki sekiz adımın ötesine geçiyor. 3. adımdaki bükülmeyi başka koordinatlara taşıyıp nereye gittiğine bakıyor. İlk okumada atlanabilir; makale bunu §9'da ele alıyor.

**Weil üzerine bir not.** (i, j) → (i + j, ij) dönüşümünün cebirsel geometride bir adı var: simetrik kare, yani bir eğrinin kendisiyle çarpımının iki çarpanın yer değiştirmesine göre bölümü. Şekil A'daki parabol köşegenin görüntüsü. Köşegen, Weil'in sonlu cisimler üzerindeki eğriler için Riemann hipotezi kanıtındaki iki nesneden biri. Öteki Frobenius'un grafiği, ve kanıt ikisinin C × C içinde nasıl kesiştiğine dayanıyor. Yani şekildeki kıvrım, Weil'in köşegeninin bir izi. Ama burada katlanan eğri doğru; noktaları i ve j tamsayıları, ve doğrunun bulunacak sıfırı yok. Weil'in yöntemi, zeta fonksiyonu incelenen eğrinin kendisini ister. ℤ için o eğri Spec ℤ, ve onun kendisiyle çarpımı yine Spec ℤ (makalenin 7. bölümü). Katlanacak bir yüzey yok. Şekil, Weil'in kullandığı işlemi yanlış eğri üzerinde gösteriyor. Doğru eğri üzerinde yapmak, eksik boyutun sağlayacağı şey.

**Lifler neden eksik koordinatlar olamaz.** Mavi çizgiler ve kırmızı çizgiler birlikte bütün ızgarayı tarif ediyor: her hücre, her aileden tam bir çizginin kesiştiği yer. Koordinat olarak kullanıldıklarında Şekil A'nın (s, n) panelini veriyorlar. Ama ikisi de i ve j'den yapılmış, yani doğrunun iki yönü. Weil'in istediği başka bir şey: yüzeyde birbirinden ayrı iki nesne, x = y köşegeni ve y = x^q Frobenius grafiği, ve onların kesişme sayısı. Tamsayılarda bu ikisi çakışıyor. Fermat'nın küçük teoremine göre her i için i^p ≡ i (mod p); yani mod p'de Frobenius her hücreyi yerinde bırakıyor ve grafiği köşegenin üstüne düşüyor. Tablodaki hiçbir koordinat seçimi onları ayırmıyor. Onları ayıran tek şey, her seferinde tek bir asal için, Fermat bölümü: i^p − i farkının p'ye bölümü. Bu, Buium'un p yönündeki türevi (makalenin 7. bölümü), ve her asal için ayrı ayrı var. Şekil C, her asal için hesaplayıp satırları yan yana koyunca ne çıktığını gösteriyor.

![Şekil C](../fig/explainer-fermat-quotient-tr.png)

*Şekil C. Sol: q_p(i) = (i^(p−1) − 1)/p mod p, i ≤ 120 ve p ≤ 400 asalları için, q_p(i)/p ile renklendirilmiş. Beyaz hücreler p'nin katları, orada tanımsız; i = 1 sütunu hep 0. Her satır kendi içinde düzenli: çarpımı toplama çeviriyor, q_p(ab) = q_p(a) + q_p(b) (mod p); yani her asalın kendi logaritması var. Satırlar birbiriyle uyuşmuyor ve resim gürültü. Sağ: p ≤ 4000 için yalnızca i = 2 sütunu. Düzgün dağılıyor ve yalnızca Wieferich asalları 1093 ile 3511'de sıfıra değiyor. Bütün asallara birden hizmet eden bir türev, bütün bu satırların arkasında tek bir fonksiyon olurdu. Şekil, böyle bir fonksiyonun görünmediğini gösteriyor: asal sayısı kadar türev var ve birbirine uymuyorlar.*

Her satırdaki gürültünün bir kısmı sıralamadan kaynaklanıyor. Aynı satırı büyüklüğe göre değil asal çarpanlara göre dizin, 2^a · 3^b'yi (a, b) noktasına koyun: temiz bir dalga çıkıyor (Şekil D). Nedeni logaritma kuralı: q_p(2^a 3^b) = a·q_p(2) + b·q_p(3) (mod p), mod p'de sarılan bir düzlem dalgası. Yani bir satır tamamen asallardaki değerleriyle belirleniyor, ve Şekil C'nin bütün düzensizliği tek bir asal × asal tablosuna iniyor: satırlar p, sütunlar ℓ, hücreler q_p(ℓ). Şekil A'nın logaritmik paneli olağan logaritmayı kullanıyor; o, "sonsuzdaki asalın" logaritması. Şekil C'nin her satırı ise tek bir p asalının logaritması. Her asalın kendi logaritması var; her biri çarpmayı toplamaya çeviriyor, ama kendi ölçeğinde. Eksik boyut, bunları tek bir nesnede birleştiren şey olurdu. Satırlar birbirine bağlanıyor mu? İlk sınama hayır diyor: 3000'e kadar 91 806 tek asal çifti p < ℓ için, bir asalın öbüründeki logaritması q_p(ℓ), tersi q_ℓ(p) hakkında hiçbir şey söylemiyor. Korelasyon −0,001 ve çiftler bağımsız, düzgün dağılmış değerlerden ayırt edilemiyor (KS-34 deneyi). Kuadratik karşılıklılık (p/ℓ) ile (ℓ/p)'yi birbirine bağlıyor, ama burada iz bırakmıyor.

![Şekil D](../fig/explainer-exponent-coordinates-tr.png)

*Şekil D. Şekil C'nin tek bir satırı (p = 101), iki biçimde dizilmiş. Sol: büyüklüğe göre, i = 1…1600; gürültü gibi görünüyor. Sağ: üslere göre, i = 2^a · 3^b noktası (a, b); şeritler çıkıyor, çünkü her asalın Fermat bölümü bir logaritma.*

Üs koordinatları Şekil A'nın (s, n) koordinatları değil. Onlar iki lifi eğri olarak düzleştirmişti. Bunlar ise çarpmayı işlem olarak düzleştiriyor, hem de logaritmadan daha kapsamlı biçimde, çünkü her asalın kendi ekseni var: 6 ile çarpmak (1, 1) adımı. Şimdiye kadar gördüğümüz her logaritma bu uzayın düz bir izdüşümü. Olağan logaritma eksenlere log 2, log 3, … ağırlıklarını veriyor ve onları tek bir çizgiye çöktürüyor; Şekil A'nın log paneli bu. p'nin Fermat bölümü q_p(2), q_p(3), … ağırlıklarını mod p kullanıyor; Şekil C'nin bir satırı bu. Bedel toplamada ödeniyor. Yalnızca 2 ve 3 eksenlerini tutun ve üç terimi de 2^a·3^b biçiminde olan x + y = z toplamlarını arayın. Ortak çarpan ayıklanınca tam dört tane var: 1 + 1 = 2, 1 + 2 = 3, 1 + 3 = 4 ve 1 + 8 = 9. Geri kalan her çözüm bu dördünden birinin bir sayıyla çarpılmış hali. Listenin sonlu olması bir teorem, S-birim denklemi, ve makalenin abc bölümünün kurulduğu gerilimin aynısı. Çarpmanın düz olduğu koordinatlarda bir toplama lifi artık bir çizgi değil, bir avuç dağınık nokta (Şekil E). Her asalın logaritmasını düz, toplamayı da sağlam tutan bir koordinat, eksik boyut olurdu.

![Şekil E](../fig/explainer-s-units-tr.png)

*Şekil E. 2^a·3^b sayıları için üs koordinatları (a, b). Sol: çarpma düz; 6 ile çarpmak (1, 1) adımı, 101'in Fermat bölümü bir şerit deseni. Sağ: toplama paramparça; bu sayılar arasında ortak çarpanı olmayan yalnızca dört x + y = z toplamı var (kalın). İnce kopyalar aynı dördünün 6, 36, 216 ve 1296 ile çarpılmışı. Kod dörtlü listeyi a < 36 ve b < 24 olan bütün 2^a·3^b sayılarına karşı denetliyor.*

**Başka asallar ve abc.** 2 ile 3'ü seçmek tarafsız bir seçim değil (Şekil F). {2, 5} ya da {2, 7} ile böyle yalnızca iki toplam var: 1 + 1 = 2, yanında da 1 + 4 = 5 ya da 1 + 7 = 8. Yani öbür asalın bir kuvveti, 2'nin bir kuvvetinin hemen yanında. {3, 5} ile, ya da içinde 2 olmayan herhangi bir kümeyle, hiç yok: tek artı tek çifttir. Toplamanın gerçekleşebilmesi için önce 2 asalı gerekiyor. {2, 3} çifti en zengini, çünkü 3, 2'nin kuvvetlerinin iki yanında da duruyor (2 + 1 ve 4 − 1). Ayrıca 8 + 1 = 9, ardışık iki kuvvetin tek örneği (Catalan sanısı, Mihăilescu 2002'de kanıtladı). Üç asalla daha çok nokta var ama yine sonlu sayıda: {2, 3, 5} için 10⁹'a kadar 17 tane bulduk. Bu toplamlar tam olarak abc sanısının ham maddesi. Her birinde a, b ve c birkaç küçük asaldan yapılmış, bu yüzden rad(abc) radikali küçük kalırken c büyük olabiliyor. log c / log rad(abc) kalitesi en yüksek 3 + 125 = 128'de (1,43); ardından 1 + 80 = 81 (1,29), 1 + 8 = 9 (1,23) ve 5 + 27 = 32 (1,02) geliyor. abc sanısı, 1 + ε'nun üstündeki kalitelerin yalnızca sonlu sayıda kez görüldüğünü söylüyor. Bu sayfanın diliyle: üs koordinatlarında çarpma her yerde düz bir adım, ama toplama neredeyse hiç çalışmıyor. Birkaç küçük asaldan yapılmış iki sayıyı toplayın; sonuç neredeyse hiçbir zaman yine küçük asallardan yapılmış bir sayı olmuyor. abc sanısı, bu istisnaların ne kadar seyrek olduğunun kesin bir ifadesi.

![Şekil F](../fig/explainer-s-unit-pairs-tr.png)

*Şekil F. Şekil E'nin sağ panelinin dört asal çifti için aynısı. Kalın: ortak çarpanı olmayan toplamlar. İnce: aynı toplamların bir sayıyla çarpılmışı. 2 asalı yoksa düzlem boş.*

**Tekrar eden şekiller.** Şekil E ve F'deki kopyalar birbirine benziyor, çünkü gerçekten aynılar. Bir x + y = z toplamını ortak bir g çarpanıyla çarpmak başka bir toplam verir, gx + gy = gz; üs koordinatlarında g ile çarpmak da bir öteleme. Yani kopyalar bir kafes oluşturuyor: her toplam türü için bir şekil, ortak çarpanın her adımında tekrar ediyor. Gözün sezdiği gibi bu üçüncü bir yön. Burada o yön ortak çarpanın kendisi; Şekil G'nin sol panelinde iki ölçek ekseni ve toplam türü için bir eksen olarak dizildi. Desen fraktal değil, bir kristal gibi periyodik: fraktal giderek küçülen ölçeklerde tekrar ederdi, bu ise sabit bir adımla tekrar ediyor. Ortak çarpanı bölünce bütün kopyalar x/z + y/z = 1 doğrusunun tek bir noktasına çöküyor (sağ panel). S-birim teoremi genellikle bu biçimde yazılıyor; abc'nin a, b ve c'yi ortak çarpansız istemesinin nedeni de bu. Fazladan yön gerçek, ama yine çarpmanın kendisi. Eksik boyutun gerektirdiği ikinci, bağımsız yön değil.

![Şekil G](../fig/explainer-s-unit-scale-tr.png)

*Şekil G. Sol: {2, 3} için her toplam dört türden biri (dikey eksen) çarpı bir 2^u·3^v ortak çarpanı (yatay eksenler); kopyalar bir kafesi dolduruyor. Sağ: ortak çarpan bölündükten sonra toplamlar x/z doğrusunun birkaç noktasına oturuyor (her toplam x/z ve y/z olmak üzere iki nokta veriyor).*

**Neden x/z + y/z = 1 doğrusu.** Bu, x + y = z'nin z'ye bölünmüş hali; aynı denklem. Değişen bakış açısı. (x, y, z) üçlülerinin uzayında x + y = z'nin çözümleri orijinden geçen bir düzlem oluşturuyor. Bir çözümü ortak bir g çarpanıyla çarpmak onu orijinden çıkan ışın boyunca kaydırıyor: 1 + 2 = 3, 6 + 12 = 18, 36 + 72 = 108, … hepsi tek bir ışın üzerinde. x/z ve y/z oranları her şey g ile çarpılınca değişmiyor (6/18 = 1/3), bu yüzden z'ye bölmek her ışını doğrunun tek bir noktasına gönderiyor. 1 + 2 = 3 ailesinin tamamı (1/3, 2/3) noktasına iniyor. Bu, sol paneldeki üçüncü yönü ortadan kaldırıyor ve gerçekten farklı her toplam için bir nokta bırakıyor. Geometride buna izdüşümsel bakış deniyor: ışınlar nokta sayılıyor. S-birim teoreminin genellikle "x + y = 1'in S-birimlerinde sonlu sayıda çözümü var" diye yazılmasının, abc'nin de a, b, c'yi ortak çarpansız istemesinin nedeni bu: ikisi de her ışından tek bir temsilci seçiyor.

Şimdi doğruya ikinci bir eksen verip ona log z'yi, Şekil A'nın sıkışan koordinatını koyalım (Şekil H). Her nokta yeniden dikey bir sütuna açılıyor: bir toplamın kopyaları, her biri kendi ölçeğinde. Sütun boyunca g ile çarpmak log g kadar düz bir adım. log(2^u·3^v) değerleri büyüdükçe birbirine yaklaşıyor, çünkü log 3 / log 2 irrasyonel. Bu yine sıkışan ızgara, bu kez kendi ekseninde. Yatayda ise yalnızca birkaç sabit konum var, toplamanın izin verdiği türler, ve aralarında hiçbir zaman yeni bir sütun belirmiyor. İki işlem ilk kez iki ayrı eksende duruyor: toplama yatayda, çarpma dikeyde. Resim iki lifin bir çarpımı gibi görünüyor, ama dengesiz bir çarpım: eksenlerden biri dolan bir ızgara, öteki bir avuç nokta. Daha çok asalla daha çok sütun çıkıyor, ama her zaman sonlu sayıda. Eksik boyut olsaydı, toplama ekseni çarpma ekseni kadar dolu olurdu.

![Şekil H](../fig/explainer-projective-log-tr.png)

*Şekil H. {2, 3} için: yatayda x/z, dikeyde log z. Dört toplamın her kopyası birkaç dikey sütundan birinde. Her sütunda yukarı çıktıkça ortak çarpan büyüyor ve noktalar sıklaşıyor; yatayda sütunların sayısı hiç artmıyor.*

**İki eksen de logaritmik.** Şekil H yatayda x/z'yi koruyor. Oranı da logaritmik ölçeğe koyun, h = log(y/x), ve resim bu sayfanın en yalın resmine dönüşür (Şekil I). İki eksen de artık u·log 2 + v·log 3 değerlerini alıyor: logaritmik koordinatın sıkışan ızgarası, iki yönde birden, ve çarpma bu ızgaranın içinde bir adım. Toplama tek bir sabit eğri oluyor. x + y = z'yi x'e bölüp logaritma alın: log(z/x) = log(1 + e^h). Bir çözüm, eğrinin tam üstünde duran bir ızgara noktası. log 3 / log 2 irrasyonel olduğu için ızgara değerleri yoğun, ve eğri pek çok ızgara noktasının çok yakınından geçiyor: şekildeki pencerede 8 nokta 0,004'ten az farkla ıskalanıyor. Tam isabet yalnızca dört kez var, Şekil E'deki dört toplam. Böyle bir eğrinin ızgarayı ne kadar yakından ıskalayabileceği Baker'ın logaritmalarda doğrusal formlar kuramının konusu; S-birim denkleminin sonluluğuna giden bilinen yol bu (burada yalnızca işaret olarak anılıyor; makale onu kullanmıyor). Daha çok asalla isabetler artıyor: ilk 2'den 6'ya kadar asal için 4, 17, 63, 190 ve 545, giderek yavaşlayarak <span class="badge calc">hesap</span> (KS-36). Her asal ızgaraya bütün bir yeni eksen veriyor; eğri ise yalnızca birkaç isabet kazanıyor. "Toplama, çarpmanın koordinatlarında bükülür" cümlesinin en yalın hâli bu: bükülme tek bir eğri, log(1 + e^h).

![Şekil I](../fig/explainer-log-log-tr.png)

*Şekil I. İki eksen de logaritmik; 2 ve 3'ten yapılmış oranlar için (\|u\|, \|v\| ≤ 12). Gri: ızgara. Mavi: log(z/x) = log(1 + e^h) eğrisi, yani x + y = z. Kırmızı: dört tam isabet, 1 + 1 = 2, 1 + 2 = 3, 1 + 3 = 4 ve 1 + 8 = 9 (kod bunları tam kesirlerle denetliyor). Turuncu: 0,004'ten yakın ıskalar.*

**Uzak kol.** Eğriyi sağa doğru izleyin (Şekil J). h büyüdükçe eğri köşegene yapışıyor: aradaki fark yaklaşık e^−h, üstel hızla küçülüyor. Orada bir isabet, y ile z'nin komşu olması demek, 8 ile 9 ya da 4374 ile 4375 gibi; ve bunlar tam olarak en yüksek kaliteli abc üçlüleri: küçük asallardan yapılmış büyük bir c. 2, 3, 5 ve 7 ile 10¹⁰'a kadar 63 isabet var; en uzağı h = 8,38'de 1 + 4374 = 4375 (kalite 1,57), ve ötesinde kol boş <span class="badge calc">hesap</span>. Eğri köşegene, birkaç asalın çarpımlarının birbirine yaklaşabildiğinden daha hızlı yaklaşıyor; abc sanısı bu yarışla ilgili <span class="badge conj">sanı</span>. Uzakta olmak tek başına yetmiyor: 3 + 125 = 128, radikali 30 küçük olduğu için h = 3,73'te 1,43 kaliteye ulaşıyor.

![Şekil J](../fig/explainer-far-branch-tr.png)

*Şekil J. {2, 3, 5, 7} için 63 isabet, abc kalitesine göre renkli. Sol: eğri ve köşegen. Sağ: köşegene uzaklık log ölçekte; eğri neredeyse düz bir çizgiye dönüşüyor, en yüksek kaliteli üçlüler en sağda.*

**Polinomlarda aynı kol.** 𝔽₂[t] üzerinde türev var, ve uzak kol farklı görünüyor (Şekil K) <span class="badge thm">teorem</span> <span class="badge calc">hesap</span>. 2, 3, 5 ve 7 yerine dört küçük indirgenemez polinomla, türevlerinin hepsi sıfır olmayan çözümler küçük h'de ve kalite 1'in altında duruyor: türev bir duvar örüyor. Daha uzaktaki her şey bir kare, türevi sıfır olan bir Frobenius kopyası, ve kalite 1'in üstüne yalnızca bunlar çıkıyor. ℤ'de ne duvar var ne Frobenius: kol açık kalıyor, ve oradaki isabetleri açıklayan bir şey yok. Eksik boyutun etki edeceği yer bu açık kol.

![Şekil K](../fig/explainer-far-branch-z-f2-tr.png)

*Şekil K. Kaliteye karşı h. Sol: tamsayılar, {2, 3, 5, 7}. Sağ: 𝔽₂ üzerinde polinomlar; türevi sıfır olmayan çözümler mavi (hepsi kırmızı çizginin, kalite 1'in altında), kareler gri (KS-37 deneyi).*

**Küçük bir asal olarak sonsuz.** Polinomlarda sonsuzdaki nokta yalnızca bir asal daha: t ile 1/t'yi değiştirmek ikisinin yerini değiştiriyor (KS-38). Tamsayılarda onları değiştiren bir şey yok, ama tek bir ölçüm onları zaten yan yana koyuyor <span class="badge calc">hesap</span>. İlk sekiz asaldan kurulan her x + y = z toplamı için her yere ne kadar yaklaştığını ölçün: bir asalda xyz'yi p'nin ne kadar yüksek bir kuvvetinin böldüğünü, sonsuzda uzak kolda ne kadar ileride durduğunu. Bu yakınlıkların saçılımı log p'ye karşı düz bir çizgiye düşüyor, ve sonsuz küçük asalların arasına, 2 ile 3'ün yakınına düşüyor (KS-45 deneyi, 3648 toplam; desen önceki bir koşudan sonra fark edildi, sonra yeni veride sınandı). 2 asalı ayrı duruyor gibi görünmüştü, ama rastgele toplamlar da aynısını yapıyor; yani bu 2'nin bir özelliği değil, eğrinin biçimiydi (KS-46). Rastgele toplamlara göre ölçülünce sonsuz küçük asalların arasında kalıyor, ama kesin yeri hangi rastgele toplamların kullanıldığına bağlı (KS-47, KS-48). Nedeni gizli bir döngü değil: rastgele toplamlarda sonsuz dahil her yer yakınlığı aynı yasayla ölçüyor, sonsuzun tek farkı sürekli olması ve log 2'den başlaması (KS-49). Tek bir ölçüm kanıt değil <span class="badge heur">sezgi</span>, ama polinomlarla aynı yönü gösteriyor: sonsuz küçük bir asal gibi davranıyor.

Ayrıntı: makale §9 (Şekil 7–14; KS-34–KS-38, KS-45–KS-49 deneyleri).

**Tablodaki delikler.** Asallar bir şeklin delikleri olarak görülebilir mi? Björner böyle bir şekil kurdu: n'ye kadarki karesiz sayılar yüzler, asallar köşeler <span class="badge thm">teorem</span>. Delikleri tam olarak sayılıyor, ve her biri tek karesiz bir b'den 2b'ye kadar, log ölçeğinde hep aynı log 2 uzunluğunda yaşıyor (Şekil L, sol; KS-40) <span class="badge calc">hesap</span>. Bir eğri üzerinde delikler eğrinin Frobenius özdeğeri α'yı hissediyor, ama yalnızca eğrinin kaç noktası olduğu üzerinden (Şekil L, sağ; KS-41). Deliklerin kendisine hiçbir şey etki etmiyor: tek doğal hamle, bir asalla çarpmak, onları log ekseni boyunca kaydırıyor. Delik saymak henüz eksik boyut değil <span class="badge heur">sezgi</span>.

![Şekil L](../fig/explainer-holes-tr.png)

*Şekil L. Sol: Björner kompleksinin her deliği log n ekseninde b'den 2b'ye bir çubuk; kesikli çizgiyi kesen çubuklar n = 100'deki delikler. Sağ: 𝔽₂ üzerinde iki eliptik eğri eksi projektif doğru, dereceye göre nokta sayıları; çizgiler α'lı formül.*

Ayrıntı: makale §9 (Şekil 15; KS-40, KS-41 deneyleri).

**Aranan şey bir pozitiflik.** Buraya kadar eksik boyut bir yön olarak tarif edildi. Son deneyler onu daha dar bir şeye indiriyor <span class="badge thm">teorem</span> <span class="badge calc">hesap</span>. Tablonun iki işlemini tek bir grupta birleştirmek yetmiyor: x ↦ ax + b dönüşümleri sayıları karıştırıyor ama giderek yavaşlayarak (KS-51). Tek bir hamle daha eklemek, x ↦ −1/x, yavaşlamayı durduruyor (KS-52). Bu hamleyi yineleyince sürekli kesirler çıkıyor, ve onların operatöründe iki tür sıfır iki ayrı doğruda görünüyor: modüler yüzeyin kendi titreşimleri Re s = ½'de, ζ'nin sıfırları ise çeyrek birim solda, γ/2'de (KS-53, KS-54). Birincileri yerinde tutan şey bir pozitiflik: öz-eşlenik bir operatörün özdeğerleri gerçel olmak zorunda. ζ'nin sıfırları için böyle bir zorunluluk bilinmiyor.

**Pozitifliği ölçmek.** Weil bu zorunluluğun ne olması gerektiğini yazdı <span class="badge thm">teorem</span>: asallardan, kutuptan ve sonsuzdaki yerden kurulan belli bir karesel form hiçbir zaman negatif olmuyorsa Riemann hipotezi doğrudur, ve tersi. Formu asallardan kurup en küçük değerine baktık (Şekil M) <span class="badge calc">hesap</span>. Gerçek asallarla sıfır çıkıyor. Tek bir asalı silin, 2'yi ya da 10 007'yi: negatif oluyor. Bir sıfırı doğrudan binde bir kaydırın: negatif oluyor. Asalları rastgele seçin: çok negatif oluyor (KS-55). Bu, asalların rastgele kümelerden hemen ayrıldığı ilk ölçüm; ama nedeni bir teorem, bir keşif değil. Formu parçalarına ayırınca bir denge görünüyor: sonsuzdaki yer veriyor, asallar götürüyor, kutup farkı kapatıyor (KS-56).

![Şekil M](../fig/explainer-weil-form-tr.png)

*Şekil M. Üstte: Weil formunun en küçük özdeğeri, log ölçekte ve işareti çevrilmiş. Mavi: gerçek asallar, yuvarlama düzeyinde sıfır. Kırmızı, turuncu, sarı: tek bir asal silinmiş. Mor: bir sıfır doğrudan δ kadar kaydırılmış. Gri: rastgele asallar. Altta: formun asallardan, kutuptan ve ∞'dan gelen payları; sağ alttaki panelde üçü birbirini götürüyor.*

**Altı asaldan on üç sıfır.** Form yalnızca "evet, pozitif" demiyor; sıfırların yerini de taşıyor <span class="badge calc">hesap</span>. Formu yalnızca 2, 3, 5, 7, 11 ve 13 asallarıyla kurun, en küçük değerini veren fonksiyonu bulun, ve onun dalgalara ayrışımına bakın. Tam 13 yerde sıfırlanıyor, ve o yerler ζ'nin 60'ın altındaki 13 sıfırı: birincisi 43 basamak doğrulukla (Şekil N; KS-57). Hesaba hiçbir sıfır girmedi. Bu sonuç bizim değil; Connes, Consani ve Moscovici'nin 2025'te duyurduğu bir sonucun küçük bir yeniden üretimi.

![Şekil N](../fig/explainer-minimal-eigenvector-tr.png)

*Şekil N. Üstte: formun en küçük özvektörünün dönüşümü (mavi) ve ζ'nin sıfırları (kırmızı); mavi eğri tam kırmızı çizgilerde dibe iniyor. Altta: her sıfırda hata. Mavi: 120 basamakla. Gri: sıradan bilgisayar duyarlığıyla. Kırmızı: 13 asalı silinince.*

**Cusp'ı kapatmak.** Ters yönden de denenebilir: önce pozitif bir yapı kurup sıfırların nereye düştüğüne bakmak <span class="badge thm">teorem</span> <span class="badge calc">hesap</span>. Modüler yüzeyin sonsuza uzanan ucunu, cusp'ı, y yüksekliğinde kesin. Ortaya çıkan sıfırların hepsi Re s = ½ doğrusunda; bu bir teorem, ve sayarak doğruladık (KS-58). Ama bunlar ζ'nin sıfırları değil: kesme yüksekliği değişince yer değiştiriyorlar. Bir sürpriz oldu: y = 1'de ζ'nin sıfırlarının hemen yanında duruyorlar (Şekil O, üstte), ve bunu beklememiştik. İkinci bir sınama nedenini gösterdi (KS-59): y = 1'de kesme, ζ'ye kritik doğrunun yarım birim sağından bakıyor ve her sıfırı bir gölge olarak görüyor. Bakış noktası doğruya yaklaştıkça gölge sıfırın üstüne oturuyor; yukarı çıkıldıkça soluyor.

![Şekil O](../fig/explainer-shadow-tr.png)

*Şekil O. Üstte: ½ doğrusundaki sıfırlar. Kırmızı: ζ'nin sıfırları (γ/2). Mavi: y = 1'de kesince çıkanlar, kırmızıların hemen yanında. Gri: y = 2 ve y = 5'te çıkanlar, ilişkisiz. Sol altta: bakış noktası doğruya yaklaştıkça uzaklık küçülüyor. Sağ altta: aynı uzaklık daha yüksekteki sıfırlarda büyüyor; kesikli çizgi ilişkisiz noktaların vereceği değer.*

Elde iki yarım var <span class="badge heur">sezgi</span>. Sıfırlar formdan okunabiliyor, ve pozitif bir yapı doğruya sıfır koyabiliyor. Eksik olan, ikisini birden yapan tek bir nesne: formun bir nedenle pozitif olduğu bir yapı. Bu ölçümlerin hiçbiri o yapının bir yüzey olduğunu göstermiyor; form, sıfırları doğruda duran her sistem için pozitif. Eksik boyut, bu sayfanın sonunda, o nedene daralmış durumda.

**Gölgelerden bir tarif.** Bu adımdaki deneylerin ortak bir yanı var: hiçbiri aranan nesneye dokunmuyor. Her biri ona bir yerden ışık tutuyor ve duvara düşen gölgeyi kaydediyor <span class="badge heur">sezgi</span>. Bir yerde bu, benzetmeden fazlası. Sıfırlar doğrudaysa, onlara kritik doğrudan a kadar uzaktan bakmak, onları a genişliğinde bir bulanıklıkla görmek demek <span class="badge thm">teorem</span>; Şekil O'nun sol alt panelindeki eğri bu bulanıklığın ölçümü. Asalların kendisi doğrudan en az yarım birim uzakta duruyor. Yani asallardan yaptığımız her ölçüm, o uzaklıktan tutulmuş bir ışık. Bilgi kaybolmuyor, ama çok küçülüyor: altı asal ilk sıfırı 43 basamakla veriyor, ve bunu ancak virgülden sonra 47. basamakta başlayan bir sayının içinden okuyarak yapıyor.

| Işık nereden tutuldu | Duvarda ne göründü | Nesne hakkında ne öğrendik |
|---|---|---|
| Logaritma ekseninden | Asalların dalgalarında sıfırlar | Üzerinde bir akış var; sıfırlar onun frekansları |
| Her asaldan ve sonsuzdan | Sonsuz küçük bir asal gibi | Her yerden aynı biçimde görünüyor |
| Weil formunun parçalarından | Sonsuz veriyor, asallar götürüyor | Üç katmanı var |
| İki işlemin grubundan | Bir hamle eksik | Simetrisi iki işlemden fazlası |
| Modüler yüzeyden | Sıfırlar yanlış doğruda | O yüzeyin içinde değil |
| Kesilmiş yüzeyden | Bulanık bir gölge | Yüzeyi kapatmak onu yakalamıyor |
| Deliklerden | Sayılıyor, kıpırdamıyor | Üzerinde etki eden bir şey gerekli |
| Altı asaldan | On üç sıfır | Katı: azı çoğunu belirliyor |

Gölgelerden nesnenin dış hatları çıkıyor: asalların ve sıfırların birlikte yaşadığı bir akış, üç katman, sonsuzun da bir asal sayıldığı bir yapı. Bu tarif yeni değil; Deninger'in ve Connes'un programları tam böyle bir nesneyi arıyor. Tarifin son parçası, sıfırları doğruda durmaya zorlayan şey, hiçbir gölgede görünmüyor: sekiz ışığın hiçbiri oraya düşmedi. Ve gölgeler, böyle bir nesne hiç olmasa da aynı olurdu; yeter ki sıfırlar doğruda dursun. Tablo nesnenin neye benzeyeceğini söylüyor, var olduğunu değil.

**Üç tür ışık.** Her gölge aynı türden değil <span class="badge heur">sezgi</span>. Gündelik ışık bir cismin yalnızca dış hatlarını gösterir. Röntgen içinden geçer ve içerideki noktaları gösterir. MR cismi çınlatır ve frekanslarını dinler. Bizim ölçümlerimiz de böyle ayrılıyor.

- **Dış hat.** Formun pozitif çıkması ve parçalarının dengesi (Şekil M). Sıfırları doğruda duran her nesne için aynı görünürdü.
- **Röntgen.** Altı asaldan on üç sıfır (Şekil N). Formu her seferinde başka bir fonksiyonla yoklamak, cisme başka bir yönden bakmak gibi; yönler bir araya gelince sıfırlar tek tek yerlerine oturuyor. Bakış uzaktan; 120 basamak bu yüzden gerekti, ve sıradan duyarlık bu yüzden dört sahte sıfır ekledi.
- **Rezonans.** Sıfırların asalların dalgalarında frekans olarak (4. adım), modüler yüzeyde de yankı olarak görünmesi. Burada benzetme neredeyse harfi harfine doğru.

Benzetmenin durduğu yer şu: röntgen kemiğin nerede olduğunu gösterir, neden orada olduğunu göstermez. Bizde resim ilke olarak zaten eksiksiz, çünkü asallar sıfırları tam olarak belirliyor. Eksik olan daha keskin bir resim değil, neden; yani hiçbir ışığın düşmediği o son parça.

**Çarpımı kaldırınca ne oluyor?** Gölgelerin, aranan nesne hiç olmasa da aynı olacağını söylemiştik. Bunu ters yönden sınadık: sıfırları doğruda tutan şeylerden birini kaldırıp ne olduğuna baktık <span class="badge thm">teorem</span> <span class="badge calc">hesap</span>. Tablo asalı bir boşluk olarak tanımlıyor: hiçbir çarpımın düşmediği yer. Tam sayılarda bu, bildiğimiz asallıkla aynı şey. Başka sayı dünyalarında değil. x + y√−5 biçimindeki sayılarda 6 iki ayrı biçimde çarpanlarına ayrılıyor: 2·3 ve (1 + √−5)·(1 − √−5). Orada "boşluk olmak" ile "asal olmak" ayrılıyor. O dünyanın sayılarını büyüklüklerine göre sayan serinin ζ'ninki gibi bir simetrisi var, ama asallar üzerinden bir çarpım olarak yazılamıyor. Sıfırlarına baktık (Şekil P): 253 sıfırın 70'i doğrunun dışında (KS-60). Aynı seri iki parçanın toplamı. Her parça tek başına bir çarpım, ve her birinin bütün sıfırları doğruda. Toplayınca çarpım bozuluyor ve sıfırlar dağılıyor. Bu sonuç bizim değil; 1935 ve 1936'dan bilinen sonuçların yeniden üretimi. Bir tahminimiz de çürüdü: sıfırların en az beşte dördünün doğruda kalacağını yazmıştık, dörtte üçünden azı kaldı.

![Şekil P](../fig/explainer-euler-product-tr.png)

*Şekil P. Üstte: x² + 5y² serisinin sıfırları. Mavi çizgiler doğrudakiler, kırmızı noktalar dışındakiler; her kırmızı nokta, doğrunun öbür yanındaki eşiyle birlikte. Sol altta: yukarı çıkıldıkça iki türün sayısı. Sağ altta: iki parçanın (A ve B) bütün sıfırları doğruda, toplamlarının dörtte üçünden azı.*

**Tam sayılara dışarıdan yaklaşmak.** Tam sayılar gerçel sayıların içinde duruyor. Öyleyse seriyi bir düğmeyle sürekli değiştirip tam sayılara varılan ânı izleyebiliriz <span class="badge calc">hesap</span>. İki düğme denedik (Şekil Q). Birincisi ızgaranın biçimini değiştiriyor: x² + c·y², ve c her gerçel değeri alabiliyor. Denediğimiz on yedi değerden yalnızca beşinde, 1, 2, 3, 4 ve 7'de, bütün sıfırlar doğruda (KS-61). Bunlar, serinin yeniden asallar üzerinden bir çarpım olduğu değerler. Aralarında sıfırlar çiftler hâlinde doğrudan ayrılıyor, ve her çift bir süre sonra geri dönüyor. Küçük tam sayıların arasında sıfırların doğruda kalacağını tahmin etmiştik; yanıldık. İkinci düğme dizinin başlangıcını kaydırıyor: 1, 2, 3, … yerine a, a + 1, a + 2, …. a = 1 tam sayılar. a = 0,999'da tek bir sıfır bile doğruda değil (KS-62): hepsi birden, a'nın 1'e uzaklığıyla orantılı bir mesafeye kaymış. Burada dört tahminin dördü de tuttu.

![Şekil Q](../fig/explainer-arithmetic-value-tr.png)

*Şekil Q. Üstte: c'nin her değerinde doğrunun dışında kaç sıfır var; yeşil noktalarda hiç yok. Sol altta: c = 5'teki üç çift, c değiştikçe; her halkanın iki ucunda çift doğruya dönüyor. Sağ altta: başlangıç a kayınca sıfırlar. Kırmızı çizgiler a = 1, hepsi doğruda; a = 0,99'da hemen yanlarında, a = 0,9 ve 0,8'de uzakta.*

İki düğmenin ortak yanı şu <span class="badge heur">sezgi</span>: sıfırlar doğruya yavaş yavaş yerleşmiyor. Düğme aritmetik değere düzgünce yaklaşıyor; sıfırlar ise ancak tam o değerde doğruya oturuyor. Tam sayıların çevresinde "neredeyse tam sayı" sayılacak bir bölge yok. Bu, aranan nedeni biraz daha daraltıyor. Simetri yetmiyor, doğru sıklıkta sayı olması da yetmiyor; bu iki ailede asallar üzerinden çarpım kaldırılınca sıfırlar dağılıyor. Çarpımın tek başına yetip yetmediği ise Riemann hipotezinin kendisi.

**Sessiz değerler ne kadar geniş, ve merdiven.** İki ayrıntıya daha baktık <span class="badge calc">hesap</span>. Birincisi: 1, 2, 3, 4 ve 7'nin hemen yanında ne oluyor? Dokuz yanın yedisinde küçük bir sessiz bölge var, binde bir ile yüzde üç arasında bir genişlikte; 3'ün ve 4'ün hemen üstünde ise binde bir uzakta bile sıfırlar ayrılmış (Şekil R, üstte; KS-63). Beş tahminimizden ikisi burada çürüdü. İkincisi: altı asaldan on üç sıfır okumuştuk; aynı okumayı üç asalla ve on asalla yineledik (KS-64). Yalnızca 2, 3 ve 5 ile on üç sıfırın on biri hâlâ iyi okunuyor. On asalla ilk sıfır 65 basamak doğrulukla çıkıyor. Her yeni sıfır bir öncekinden daha zor okunuyor, bir merdivenin basamakları gibi (sol altta). Burada dürüst olmak gerek: bu iki gözlemin ikisi de, sonradan yaptığımız kaynak taramasına göre, başkalarının 2025 ve 2026'da yazdığı sonuçların örnekleri <span class="badge thm">teorem</span>.

![Şekil R](../fig/explainer-quiet-ladder-tr.png)

*Şekil R. Üstte: beş özel değerin iki yanında, beş ayrı uzaklıkta, doğrunun dışında kaç sıfır var; yeşil kutularda hiç yok. Sol altta: on üç sıfırın her birinin okunma hatası, üç pencerede; aşağısı daha doğru. Sağ altta: formun özdeğerleri; üç pencerede de tam 14 tanesi büyük, kalanı çok küçük.*

**Pozitiflik nedir?** Bu adımda sık sık "pozitiflik" dedik <span class="badge heur">sezgi</span>. Bir sayının karesi negatif olamaz, ve bunu bilmek için sayının kendisini bilmeniz gerekmez; "bu bir kare" demek yeter. Weil'in formu her sınama fonksiyonuna asallardan hesaplanan bir sayı veriyor, ve Riemann hipotezi bu sayının hiç negatif çıkmamasına denk <span class="badge thm">teorem</span>. Biz ölçtük ve negatif çıkmadı. Ama ölçmek bir neden vermez. Neden, formun gizli bir kare olduğunu göstermek olurdu: bir şeyin uzunluğunun karesi. Eğrilerde o "bir şey" biliniyor, bir yüzey üzerindeki kesişme. Tam sayılarda yalnızca en küçük durumda biliniyor: hiçbir asalın girmediği kadar kısa bir pencerede <span class="badge thm">teorem</span>. Bütün asallar için bilinmiyor; eksik boyut dediğimiz şey o.

**Sondan başa çalışmak.** Aranan yapı bilinmiyor; ama var olsaydı neleri sağlaması gerektiğini yazabiliriz, bir evin planını çizmek gibi <span class="badge heur">sezgi</span>. Plan evi kurmaz; ama bir adayın eve benzemediğini hemen gösterir. Deneylerden dokuz maddelik bir liste çıkardık ve kurduğumuz adayları ona karşı koyduk (Şekil S). Her biri bir maddede düşüyor.

| Aday | Neden düştü |
|---|---|
| Yalnızca simetri | Çarpım yok; sıfırların dörtte birinden fazlası doğrudan ayrılıyor |
| Tam sayılara yakın bir dizi | Çarpım yok; sıfırların hepsi birden ayrılıyor |
| Yüzeyi kesip kapatmak | Sıfırlar doğruda, ama yanlış sıfırlar |
| Delikleri saymak | Üzerinde etki eden bir şey yok |
| Rastgele asallar | Form negatif çıkıyor |

Listenin bir sınırı var, ve onu saklamamak gerek. Dokuz maddenin sekizi, sıfırlar doğrudaysa kendiliğinden sağlanıyor. Asıl madde, formun neden bir kare olduğu, hiçbir deneyimizin dokunamadığı madde. Liste neyin aranan yapı olamayacağını söylüyor; yapının var olduğunu söylemiyor.

![Şekil S](../fig/explainer-specification-tr.png)

*Şekil S. Dokuz madde (sütunlar) ve altı aday (satırlar). Kırmızı kutu adayın düştüğü madde. Taralı iki sütun bizim aletlerimizle sınanamıyor; bunlardan S2, "karenin nedeni", asıl aranan şey.*

Ayrıntı: makale §9 (Şekil 16–22; KS-51–KS-64 deneyleri).

## Yol ve üzerindeki altı fikir

**tablo → boşluklar → bir kez saymak → spektrum → toplama lifi → buluşma → eksik boyut**

| Fikir | Bu sayfada nerede |
|---|---|
| 1 · Tek bir nesnede iki lif | Başlamadan önce; adım 1 |
| 2 · Asallar boşluklar | Adım 1 |
| 3 · Logaritma çarpmayı toplamaya çevirir: bütün tabloda ve 1'in çevresinde | Başlamadan önce; adım 2 ve 8 |
| 4 · Tekrarla saymaktan bir kez saymaya: Möbius ve Fourier | Adım 3 ve 4 |
| 5 · Büyüklüğe karşı bölünebilirlik | Adım 2 ve 6 |
| 6 · Eksik boyut: iki işlem tek bir doğruda | Adım 5, 7, 8 ve 9 |

## Kendinizi sınayın

<details><summary>1. 2'den 20'ye kadar olan tabloda 17 kaç kez görünür, 18 kaç kez?</summary><p>17 hiç görünmez (asal). 18 dört kez: 2·9, 3·6, 6·3, 9·2. d(18) = 6 böleninden 1·18 ve 18·1 silinmiş.</p></details>

<details><summary>2. 2, 3, 5 ve 7'ye bölünen sıfırdan farklı en küçük tamsayı kaçtır, ve bu adım 2'deki eşitsizlikle nasıl ilişkili?</summary><p>210. log 2 + log 3 + log 5 + log 7 = log 210 ≤ log |N|: bölünebilirlik büyüklüğe alttan sınır koyuyor.</p></details>

<details><summary>3. Şekil 2'deki spektrum Riemann hipotezini neden kanıtlamaz?</summary><p>Tepeler sıfırların sanal kısımlarını, yani frekansları okur. Hipotez gerçel kısım hakkında; veriyi farklı üslerle ölçeklemek tepeleri kaydırmıyor, dolayısıyla ölçüm gerçel kısma kör.</p></details>

<details><summary>4. Mason–Stothers'ın ispatındaki araç tamsayılarda neden yok?</summary><p>İspat polinomun türevini kullanıyor. ℤ üzerinde Leibniz kuralına uyan türevler var (her asala bir ağırlık), ama toplamsal olan, yani D(a + b) = D(a) + D(b) sağlayan, sıfırdan farklı bir tane yok.</p></details>

<details><summary>5. Form faktörünün platosu neden "toplama lifi" sayılıyor?</summary><p>Bogomolny–Keating platoyu, p ve p + h asal çiftleri için Hardy–Littlewood sanısından türetiyor. Bu, tablodaki j − i = h fark liflerinin bir sorusu; tekil serisi Goldbach'ınkiyle aynı biçimde.</p></details>

## Bu sayfanın söyleyemedikleri

- Burada yeni bir şey kanıtlanmıyor; makalede de yeni teorem yok. Rozetler, her cümlenin hangi türden bilgi olduğunu söylüyor.
- <span class="badge calc">hesap</span> rozetli her şey sonlu bir aralıkta görülen bir şey. Depodaki önkayıtlar, neyin ne zaman öngörüldüğünü gösteriyor.
- Lean sayfasının okuyucu sınaması (adları görmeyen okuyucular fikirleri geri kurabiliyor mu) bu sayfa için henüz yapılmadı.
- Adım 2'deki araç, ζ'nin sıfırları hakkında yakın zamanda duyurulan bir Lean argümanında da kullanılıyor ([ayrı okuyucu sayfası](https://xinmurat.github.io/lean-ispat-anlatimi.html)); bu sayfa ve makale o argümanın doğruluğu hakkında bir şey söylemiyor.
