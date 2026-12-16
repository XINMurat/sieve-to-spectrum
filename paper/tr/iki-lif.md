---
layout: paper
lang: tr
other: ../en/two-fibers.html
title: "Çarpım Tablosunun İki Lifi"
description: "Tek bir çarpım tablosundan kurulan, klasik asal sayılar kuramının bir haritası."
---

# Çarpım Tablosunun İki Lifi: Klasik Asal Sayılar Kuramının Bir Haritası

*Türkçe okuma sürümü. Taslak, 2026-12-11, gözden geçirme 2026-12-13; kaynakça 2026-12-12'de doğrulandı (dokuz kaynak 2026-12-13'te eklendi ve doğrulandı). İngilizce asıl metin: [`paper/en/two-fibers.md`](../en/two-fibers.md). Okuyucu anlatımı: [anlatim.html](anlatim.html).*

**Yazar:** M. Çağlıyan

## Özet (taslak)

Çarpım tablosu iki ayrı düzey kümesi ailesi taşır: *çarpma lifleri* {(i, j) : ij = n} ve *toplama lifleri* {(i, j) : i + j = s}. Bu yazı, klasik asal sayılar kuramının büyük bir kısmının bu iki lif üzerine sorulan sorular olarak düzenlenebileceğini gösteriyor:
- asallar çarpma liflerinin boşluklarıdır;
- bu lifleri saymak bölen fonksiyonuna, Erdős'ün çarpım tablosu problemine, Möbius tersine, Euler çarpımına ve zeta fonksiyonunun sıfırlarına götürür;
- toplama lifleri Goldbach'a ve Hardy–Littlewood tekil serisine götürür; sıfırlar Goldbach sayısının ortalamasında yeniden görünür (Fujii);
- radikallerin ortalaması aynı sıfırları yarı yükseklikte taşır;
- zor problemler iki lifin buluştuğu yerde durur: abc sanısı, onun polinom karşılığı Mason–Stothers, ve Pasten'in aritmetik türevleri;
- ispatların neden yalnızca fonksiyon cisimlerinde var olduğu: orada çarpım tablosu bir yüzey, ℤ'de değil;
- son bölüm bükülmenin nereye gittiğini izliyor: denenen her koordinat bir işlemi ötekinin pahasına düzleştiriyor, ve çarpmanın ızgara olduğu yerde toplama, ızgarayla yalnızca sonlu kez buluşan tek bir eğri (S-birim denklemi); Weil ölçütünün istediği pozitiflik asallardan ölçülebiliyor, ama nedeni görünmüyor; Euler çarpımı kaldırılınca sıfırlar doğruyu terk ediyor;
- aynı desen bölen fonksiyonundan Langlands programına uzanan yedi basamaklı merdivende tekrarlanıyor: sıfırların çift korelasyonunda rampayı asallar, platoyu Hardy–Littlewood asal çiftleri veriyor.

**Bu yazıdaki hiçbir sonuç yeni değildir.** Sunulan şey, bu sonuçların türetilebildiği tek bir nesne ve okurun kendisinin koşturabileceği kısa hesaplardır.

## Yazının planı

| § | Başlık | Ana klasik sonuçlar | Şekil | Depodaki kaynak |
|---|---|---|---|---|
| 1 | Tablo ve iki lifi | d(n), boşluk olarak asallar, köşegende kareler, ij = N hiperbolü ve Dirichlet bölen problemi, logaritma, Erdős–Ford | Şekil 1, 1b: iki koordinatta tablo | 01 §1, §4 |
| 2 | Çarpma lifleri, elementer | Sundaram eleği; yalnızca a/d oranı önemli; indirgenemez ≠ asal (Hilbert monoidi) | — | 01 §2 ve eki |
| 3 | Çarpma lifleri, analitik | Möbius tersi; Euler çarpımı; açık formül; ψ(x) − x spektrumunda ζ'nin sıfırları | Şekil 2: γ_k ile spektrum | 01 §5–7 |
| 4 | Radikal | Σ rad(n) ~ C x²/2; hata terimi γ/2'yi taşır | Şekil 3: γ_k/2 ile spektrum ve sıfır kopyaları | 22 (KS-14a/c) |
| 5 | Toplama lifleri | Goldbach lifi; Hardy–Littlewood; ortalamada ve doğru ağırlıklarla noktasal kalanda sıfırlar; moiré bantları; Erdős–Szemerédi | Şekil 4: kuyruklu yıldız, yıldız / HL, moiré bantları | 04, 24 |
| 6 | Liflerin buluştuğu yer | abc ve kalite; 𝔽₂[t]'de Mason–Stothers; aritmetik türev ve toplamsallık kusuru; Pasten | Şekil 5: kalite, ℤ ile 𝔽₂[t] | 21–23 |
| 7 | Neden: eksik boyut | Weil ve C × C; Spec ℤ × Spec ℤ; 𝔽₁ ve blueprint'ler; shtuka'lar | — | 01 §8–9, 09 |
| 8 | Merdivende iki lif | Montgomery, Bogomolny–Keating, Goldston–Montgomery; Deligne; Kuznetsov | Şekil 6: 22 491 sıfırın çift korelasyonu ve form faktörü | 02, 08, 09; KS-17 |
| 9 | Bükülme nereye gidiyor | Fermat'nın küçük teoremi; Fermat bölümleri; S-birim denklemi; Beurling'in genelleştirilmiş asalları; Weil ölçütü; Mayer'in transfer operatörü; Epstein ve Hurwitz zeta fonksiyonları; küçük destekte pozitiflik | Şekil 7–22: üç koordinat, Fermat bölümleri, S-birimleri, ortak çarpan, iki eksen, iki logaritmik eksen, uzak kol, ℤ ile 𝔽₂[t] yan yana, Björner'in delikleri, Weil formu, en küçük özvektörü, kesik cusp, çarpımsız seriler, gerçel parametre, sessiz aralıklar ve merdiven, şartname | KS-27–66 |
| — | Yöntem üzerine bir not | Önkayıtlı hesaplar ve saklanan çürütmeler; yapay zekâ desteğinin beyanı | — | 25, README |

Her bölüm aynı kalıbı izler: **tablo üzerinde bir soru → bilinen cevap (atıfla) → kısa bir hesap ya da şekil.**

---

## 1. Tablo ve iki lifi

Pozitif tamsayıları bir karenin üst kenarına ve sol kenarına yazın, (i, j) hücresine de ij çarpımını koyun. Bu tabloyu her öğrenci görmüştür (Şekil 1). Daha az fark edilen şey, tablonun aritmetiğin iki işlemini birden taşıdığıdır: her hücrenin bir *değeri* (ij) vardır, ve her hücre bir *ters köşegen* (i + j) üzerinde durur. Aynı değeri taşıyan hücrelerin kümesine **çarpma lifi**, aynı ters köşegendeki hücrelerin kümesine **toplama lifi** diyoruz:

$$M_n = \{(i,j) : ij = n\}, \qquad A_s = \{(i,j) : i + j = s\}.$$

İki aile çok farklı davranır. Toplama lifleri olabildiğince düzenlidir: A_s tam s − 1 hücre içerir, s − 1'e kadar her satırda bir tane. Çarpma lifleri ise düzensizdir: M_n, n'nin bölen sayısı kadar, yani d(n) hücre içerir. d(n) bir asalda 2'dir, n = 720720 = 2⁴·3²·5·7·11·13'te 240'a çıkar, sonraki asalda yeniden 2'ye düşer. Yazının geri kalanının neredeyse tamamı, düzensiz aileyi anlamaya, sonra da onun düzenli aileye göre nasıl durduğunu anlamaya çalışıyor.

**Asallar boşluklardır.** İlk satırı ve ilk sütunu silin; böylece 1 artık çarpan olarak kullanılamaz. Bir n ≥ 2 sayısı şimdi d(n) − 2 kez görünür, çünkü 1·n ve n·1 yazılışları gitmiştir. Hiç görünmemesi, tam olarak d(n) = 2 olması, yani n'nin asal olması demektir:

$$\{2, \dots, N\} \setminus \{ij : 2 \le i, j \le N\} = \{N\text{'ye kadar asallar}\}.$$

Bu elbette asalın tanımının başka bir dille söylenişi, ve sayımı hesaplamak deneme bölmesinden ucuz değil. Aslında Eratosthenes eleğinin kendisi: her i'nin katlarını silmek, küçültülmüş tablonun i. satırını silmektir. Değeri, verdiği bakış açısında. Asal, özel bir niteliği olan bir sayı değildir; *tablonun boşluk bıraktığı bir yerdir*.

**Kareler köşegendedir.** Tablo simetriktir: (i, j) ve (j, i) hücreleri aynı değeri taşır. Bu yüzden n'nin bölenleri ikişer hücre halinde eşleşir. Tek istisna i² = n olan bölen: onun hücresi köşegende durur ve kendisiyle eşleşir. Dolayısıyla d(n), tam olarak n bir tam kare olduğunda tektir. Bu sonuç doğrudan resimden okunur.

![Şekil 1](../fig/figure1-tr.png)

*Şekil 1.* İlk satırı ve sütunu silinmiş tablo (satır ve sütunlar 2…16). Kırmızı: M₁₂ lifinin dört hücresi. Mavi: A₁₄ ters köşegeninin hücreleri. Yeşil: ij = 30 hiperbolü; içindeki hücreler 30'a kadarki bütün değerleri taşıyor. Alt şerit: 2…30 arası sayılar, asallar turuncu; hiçbiri bir hücrenin değeri değil. `paper/fig/sekil1_tablo.py` ile üretildi.

**Hiperbol.** N'yi sabitleyin ve hangi hücrelerin en fazla N değerini taşıdığına bakın. Bunlar ij ≤ N olan hücrelerdir; onları daha büyük değerlerden ayıran sınır ij = N hiperbolüdür. N'ye kadar her sayı bu hiperbolün altında görünür, üstündeki her değer ise işe yaramayacak kadar büyüktür. Hiperbolün altındaki hücreleri saymak, n ≤ N olan bütün M_n çarpma liflerini birden saymaktır:

$$\sum_{n \le N} d(n) = \#\{(i,j) : ij \le N\} = \sum_{i \le N} \Big\lfloor \frac{N}{i} \Big\rfloor.$$

Hiperbol köşegene göre simetriktir ve köşegeni i = j = √N'de keser. Bu yüzden altındaki bölge, i ≤ √N şeridinin iki kopyasıdır; iki kopya √N × √N'lik bir karede çakışır:

$$\sum_{n \le N} d(n) = 2\sum_{i \le \sqrt N} \Big\lfloor \frac{N}{i} \Big\rfloor - \lfloor \sqrt N \rfloor^2 = N \log N + (2\gamma_E - 1)N + O(\sqrt N).$$

Burada γ_E ≈ 0,5772 Euler sabiti. Bu, Dirichlet'nin hiperbol yöntemidir [Dirichlet 1849]. Hata teriminin büyüklüğü (Dirichlet'de √N; o günden beri iyileştirildi ama N^{1/4+ε} olduğu hâlâ bilinmiyor) Dirichlet bölen problemidir. Aynı kare, elekten herkesin bildiği bir olguyu da açıklıyor: N'ye kadarki boşlukları bulmak için i ≤ √N satırlarını silmek yeter, çünkü hiperbolün altında i, j ≥ 2 olan her hücrenin küçük koordinatı en fazla √N'dir. 3. bölüm bu sayımdan başlıyor.

**Logaritma: bir lif ötekine dönüşüyor.** Sütunları j'ye değil u = log j'ye, satırları i'ye değil v = log i'ye yerleştirin (Şekil 1b). O zaman ij = n, u + v = log n olur: her çarpma lifi bir toplama lifine dönüşür, ij = N hiperbolü de u + v = log N doğrusuna. Çarpım tablosu bir toplama tablosu olmuştur. Logaritma cetvellerinin ve hesap cetvelinin arkasındaki fikir budur. Aşağıdaki analitik bölümlerin u = log x değişkeninde çalışmasının nedeni de budur. 5. bölüm aynı fikrin yerel bir versiyonuyla, 1 sayısının çevresinde karşılaşacak.

Öyleyse iki lif, iki ayrı koordinat sisteminde görülen aynı şeymiş gibi görünüyor. Değil, ve nedeni bütün yazının ipliği. Yeni koordinatlarda satırlar log 1, log 2, log 3, … noktalarında durur ve bu noktalar eşit aralıklı değildir: log(n + 1) − log n aralıkları 1/n gibi küçülür. Çarpma liflerinin düzensizliği ortadan kalkmamış, satırların konumlarına taşınmıştır. Tamsayılar toplama için eşit aralıklıdır, logaritmaları değildir; hiçbir koordinat değişikliği bir nokta kümesini iki işlem için birden eşit aralıklı yapmaz. Yani toplama liflerini ya da çarpma liflerini düzleştirebilirsiniz, ikisini birden değil; burada önemli olan anlamda: işlemin kendisinin koordinatta bir öteleme olması anlamında. Eğri olarak iki aile birden düzleştirilebilir: lifleri koordinat olarak almak yeter, (s, n) = (i + j, ij). Orada her toplama lifi dikey, her çarpma lifi yatay bir çizgi. Bedel başka yerde ödeniyor. Dönüşüm tabloyu, Jacobian'ı i − j'nin sıfır olduğu köşegen boyunca katlıyor. Hücreler artık bir ızgara oluşturmuyor: (s, n) tam olarak s² − 4n bir tam kare olduğunda, yani t² − st + n ℤ üzerinde çarpanlarına ayrıldığında bir hücre. Bir toplama lifi boyunca bir adım, (i, j) → (i + 1, j − 1), n'yi j − i − 1 kadar değiştiriyor; bu da bulunulan yere bağlı. Bükülme ortadan kalkmadı; hangi noktaların var olduğuna ve aralarında nasıl hareket edildiğine taşındı. İki işlemin de öteleme olduğu bir koordinat, hem toplamaya hem çarpmaya saygı gösteren bir dönüşüm olurdu; ℤ'nin özdeşlik dışında böyle bir dönüşümü yok. İki işlemin bir arada göründüğü her soru, başta Goldbach ve abc, tam olarak bu uyumsuzlukta durur.

Zeta fonksiyonunun sıfırları da bu uyumsuzluğun içinden giriyor. log n konumlarının fonksiyonları doğal olarak u değişkeninde Fourier analiziyle incelenir, ve Σ Λ(n) n^{−s} = −ζ′(s)/ζ(s) gibi Dirichlet serileri tam olarak böyle dönüşümlerdir. 3. ve 4. bölümler spektrumları bu yüzden u = log x'te ölçüyor.

![Şekil 1b](../fig/figure1b-tr.png)

*Şekil 1b.* Şekil 1'deki tablo; her satır v = log i'ye, her sütun u = log j'ye yerleştirilmiş. M₁₂ lifi ve ij = 30 hiperbolü artık eğimi −1 olan düz doğrular; Şekil 1'de düz olan A₁₄ ters köşegeni artık bir eğri; satır ve sütunlar büyüdükçe birbirine sıkışıyor. `paper/fig/sekil1b_log_tablo.py` ile üretildi.

**Tabloda kaç farklı değer var?** N × N tablonun N² hücresi var, ama farklı değerlerin sayısı çok daha az. Erdős bunun kaç olduğunu sordu ve farklı değerlerin oranının 0'a gittiğini gösterdi [Erdős 1955, 1960]. Kesin mertebeyi Ford buldu [Ford 2008]:

$$|\{ij : 1 \le i, j \le N\}| \asymp \frac{N^2}{(\log N)^{\delta}(\log\log N)^{3/2}}, \qquad \delta = 1 - \frac{1 + \log\log 2}{\log 2} \approx 0{,}086.$$

Yani tablodaki değerlerin neredeyse hepsi tekrar ediyor: çarpma lifleri yalnızca düzensiz değil, aynı zamanda yoğun biçimde kümelenmiş. Ford'un üssünün arkasında, tipik bir tamsayının kaç asal çarpanı olduğuna dair Erdős–Kac resmi var.

**İki soru.** Yazının geri kalanı tabloya iki tür soru soruyor.

- *Çarpma lifleri boyunca:* boşluklar (asallar) nasıl dağılır, lifler ortalamada ne kadar büyüktür? Bu soru Möbius tersi ve Euler çarpımı üzerinden zeta fonksiyonunun sıfırlarına götürür (3–4. bölümler).
- *Toplama lifleri boyunca:* boşluklar belli bir ters köşegenle nasıl kesişir? A_s'nin iki koordinatı da asal olan hücrelerinin sayısı, s'nin Goldbach sayısıdır (5. bölüm).

En derin açık problemler bu iki soru türünün buluştuğu yerde duruyor: a ile b aynı toplama lifindeyken, a, b ve c = a + b'nin çarpma yapısı nasıl olabilir? Bu abc sanısıdır ve 6. bölümün konusudur.

**1. bölümü yeniden üretmek.** Boşluk ve köşegen ifadeleri birkaç satırla kontrol edilebilir; depodaki `code/s01_carpim_tablosu_asallik.py` dosyasına bakın.

---

## 2. Çarpma lifleri, elementer

Çarpma liflerine sorulabilecek ilk soru şu: satırlar ve sütunlar 1, 2, 3, … değil de başka bir aritmetik dizi olursa ne olur? Bu bölümdeki cevapların hepsi elementer, ve biri eski. Birlikte, 1. bölümdeki "boşlukların" bir çarpma yapısı içindeki *konumun* özelliği olduğunu gösteriyorlar. Bunun hikâyenin tamamı olmadığına da ilk kez burada bakıyoruz.

**Aritmetik diziler ve Sundaram eleği.** Tablonun iki kenarına a_n = a + (n − 1)d dizisini koyun. İki terimin çarpımı ne zaman yine aynı dizinin bir terimi olur, ve hangisi? u = i − 1, v = j − 1 yazarak:

$$(a + ud)(a + vd) = a + md \iff m = \frac{a(a-1)}{d} + a(u+v) + duv.$$

Dolayısıyla tablo tam olarak **d, a(a − 1)'i böldüğünde** kendi üzerine kapanır. O zaman bileşik terimler, ilki dışındaki iki terimin çarpımlarıdır (a = 1 olduğunda ilk terim birimdir ve 1. bölümdeki gibi silinir), yani bazı u, v ≥ 1 için indisi m + 1 olan terimler. a = 1, d = 2 için dizi tek sayılardır ve koşul m = u + v + 2uv olur. Bu biçimdeki bütün indisleri atınca geriye tam olarak tek asalların indisleri kalır. Bu, Sundaram eleğidir [Aiyar 1934]. Genel formül, Sundaram yapısının başka modüllere bilinen genellemesinin kapalı biçimde yazılmış halidir.

**Yalnızca oran önemli.** Şimdi adım d herhangi bir reel sayı olsun, örneğin 0,001, ve çarpımları d biriminde ölçelim: x ⋆ y = xy/d. Her terim d·(r + n − 1) biçiminde yazılabilir, r = a/d, ve d sadeleşir:

$$\frac{d(r+u)\cdot d(r+v)}{d} = d\,(r+m) \iff m = r(r-1) + r(u+v) + uv.$$

Bu, her u ve v için tam olarak r tamsayı olduğunda tamsayıdır. Yani d ne olursa olsun, tablo r'den başlayan tamsayıların çarpım tablosudur, yalnızca başka bir birimle yazılmış. r = 1 için boşluklar d = 0,001'de de, d = √2'de de, d = π'de de asal indislerde durur. r = 2 için n + 1'in asal olduğu n indislerinde dururlar. r = 3/2 için hiçbir çarpım diziye düşmez. Yukarıdaki d \| a(a − 1) koşulu, bu ifadenin tamsayı birimlerle yazılmış halidir. Demek ki boşluk, bir sayının büyüklüğünün ya da yazıldığı birimin değil, çarpma yapısı içinde tuttuğu yerin özelliğidir.

**İndirgenemez, asal değildir.** Aynı hesap daha az tanıdık bir tablo da veriyor. r = 10 alın: satırlar ve sütunlar 10, 11, 12, … olur ve iki elemanın çarpımı yine tabloda bir elemandır. Bu tablonun boşlukları, iki elemanın çarpımı olmayan elemanlardır. 10'dan 99'a kadar her eleman bir boşluktur, çünkü en küçük çarpım 100'dür. 100'ün üstünde de pek çok bileşik sayı boşluktur: 102 = 6 · 17, ama 6 tabloda yok. Ve boşluklara ayrışma tek değildir:

$$180 = 10 \cdot 18 = 12 \cdot 15,$$

dört çarpanın dördü de tablonun boşlukları. Bu, Hilbert'in 4'e bölümünden 1 kalan sayılar monoidindeki ({1, 5, 9, 13, …}) olgunun aynısı: orada 441 = 9 · 49 = 21 · 21, ve 9, 21, 49'un hepsi indirgenemez. Çarpanlara ayırmanın tekliğinin böyle bozulması koca bir kuramın konusu [Geroldinger–Halter-Koch 2006].

"Asal" sözcüğü sessizce ikiye ayrılmış oldu. Bir eleman, başka iki elemanın çarpımı değilse **indirgenemezdir**: bu tablonun boşluğudur, ve her böyle tablonun boşlukları vardır. Bir çarpımı böldüğünde mutlaka çarpanlardan birini bölüyorsa **asaldır**: çarpanlara ayırmayı tek yapan budur. Pozitif tamsayıların tam tablosunda iki kavram çakışır. Bunun standart ispatı Öklid lemmasıdır; o da Öklid algoritmasından, yani **çıkarmadan** geçer. 10'dan başlayan tabloda çıkarma kümenin dışına taşar ve ispatın yürüyeceği yer kalmaz.

Bütün yazının temasının ilk somut örneği burada. Çarpma lifleri tek başlarına boşlukların *nerede* olduğunu belirler. Boşlukların asal gibi davranması, yani ayrışmanın tek olması, tamsayıların toplama yapısını zaten gerektirir. 6. bölüm aynı bağımlılıkla çok daha keskin bir biçimde karşılaşacak.

**2. bölümü yeniden üretmek.** Kapanış koşulu ve bileşik indis formülü, sekiz (a, d) çifti için kaba kuvvetle karşılaştırılıyor: `code/s02_aritmetik_dizi_genelleme.py`. Reel adım ve kaydırılmış tablo ifadeleri, depodaki 01. yazının §2 ekinde tam kesirli aritmetikle hesaplanıyor.

---

## 3. Çarpma lifleri, analitik

1\. bölüm çarpma liflerini *tekrarlarıyla* saydı: hiperbolün altındaki hücreler. Bu sayım pürüzsüz ve iyi anlaşılmış. Oysa asallar tam iki hücreli liflerdir, ve bu bölümün sorusu onları bu türden sayımların içinden nasıl okuyacağımız. Cevap klasik ve Möbius'tan Riemann'a uzanıyor. Tablodan bakınca şekli basit: lif büyüklüklerinin bir toplamı asalları göremez, liflerin işaretli bir birleşimi görebilir, ve bu işaretli birleşim zeta fonksiyonunun sıfırlarına götürür.

**Toplamlar lifleri görmez.** Aşağıdaki, büyüme mertebeleri üzerine bir sezgi, bir teorem değil. Akla gelen ilk deneme, kolay hesaplanan bir toplamı bir başkasından çıkarıp geriye asalların kalmasını ummak. Bu işe yaramaz, ve nedeni büyüme mertebeleri. Σ_{n≤N} n·d(n) ~ ½N² log N gibi tablo toplamları, ya da N'nin polinomları, b ≥ 0 olmak üzere N^a (log N)^b gibi büyür. N'ye kadarki asalların toplamı ise N²/(2 log N) gibi büyür: girdilerin hiçbirinde olmayan bir 1/log N çarpanı taşır, ve onların hiçbir doğrusal birleşimi bu çarpanı yaratamaz. Her lifin büyüklüğü bir toplamda görünür; *hangi* liflerin tam iki hücreli olduğu görünmez.

**İşaretli birleşimler görür: Möbius tersi.** "Tekrarıyla say"ı "bir kez say"a çeviren işlem Möbius tersidir. n'nin bölenleri üzerinde şu özdeşliktir:

$$\sum_{d \mid n} \mu(d) = [n = 1],$$

yani n'nin bütün lifini tek bir bite indirir. Lifin her hücresine ağırlık veren logaritmaya uygulanınca von Mangoldt fonksiyonunu verir:

$$\Lambda(n) = \sum_{d \mid n} \mu(n/d)\log d, \qquad \sum_{d \mid n}\Lambda(d) = \log n.$$

Λ(n), n bir p asalının kuvveti olduğunda log p, değilse 0'dır. Girdi log n asallar hakkında hiçbir bilgi içermez; bilgiyi, tablonun bölünebilirlik yapısı boyunca ilerleyen μ işaretleri çıkarır. Kısmi toplamı, Chebyshev'in ψ(N) = Σ_{n≤N} Λ(n) fonksiyonu, N gibi büyür; bu asal sayı teoremidir [Hadamard 1896, de la Vallée Poussin 1896].

**Euler çarpımı.** Aynı işlemin çarpımsal bir biçimi de var. Tablonun bütün n'ler üzerindeki toplamını boşlukları üzerinden bir çarpım olarak yazmak,

$$\zeta(s) = \sum_{n \ge 1} n^{-s} = \prod_p \frac{1}{1 - p^{-s}} \qquad (\operatorname{Re} s > 1),$$

çarpanlara ayırmanın tekliğinin, dolayısıyla 2. bölüme göre bu tablonun boşluklarının asal olmasının yeniden söylenişidir. Logaritma almak asalları kuvvetleriyle birlikte verir: Σ_p Σ_k p^{−ks}/k. Kuvvetleri ayıklamak yine bir Möbius tersidir, ve asalları bir kez sayılmış olarak verir:

$$P(s) = \sum_p p^{-s} = \sum_{k \ge 1}\frac{\mu(k)}{k}\log\zeta(ks).$$

Bu formül Glaisher'e uzanır [Glaisher 1891]. Tablonun dilinde, 1. bölümdeki küme farkının analitik biçimidir: bütün sayılar eksi küçültülmüş tabloda görünenler.

**Bilgi nerede: hata terimi.** ψ(N) ~ N, ortalamada kaç asal olduğunu söyler, nerede olduklarını söylemez. Konumları ψ(x) − x hata terimindedir, ve Riemann'ın açık formülü [Riemann 1859; von Mangoldt 1895] bu terimin neyden yapıldığını söyler:

$$\psi(x) = x - \sum_{\rho} \frac{x^{\rho}}{\rho} - \log 2\pi - \tfrac12 \log\!\left(1 - x^{-2}\right).$$

Toplam, ζ'nin aşikâr olmayan ρ = β + iγ sıfırları üzerindendir. Her ρ, ρ̄ sıfır çifti 2x^β cos(γ log x − φ)/\|ρ\| biçiminde bir dalga katar. 1. bölümün u = log x değişkeninde bu, frekansları γ olan kosinüslerin toplamıdır. Yani asalların düzensizliği, tam olarak, frekansları zeta sıfırlarının yükseklikleri olan dalgaların üst üste binmesidir.

**Sıfırları tablodan okumak.** Formül tersine de işletilebilir. ψ(x)'i 10⁷'ye kadar bir elekle hesaplayın, x'i çıkarın, √x'e bölün, ve u = log x'te Fourier dönüşümünü alın. Şekil 2 sonucu gösteriyor: spektrumun tepeleri ilk on sıfırda, γ₁ = 14,13'ten γ₁₀ = 49,77'ye kadar; hiçbir yerde karmaşık analiz kullanılmadı. Bir çarpım tablosundan başlayan bir hesabın ζ'nin sıfırlarını taşıması bir keşif değil; açık formülün görünür hale gelmesi. Ama yazının başlığındaki iddianın bildiğimiz en açık resmi: spektrum zaten tablonun içinde.

![Şekil 2](../fig/figure2-tr.png)

*Şekil 2.* Üstte: 100 ≤ x ≤ 10⁷ için (ψ(x) − x)/√x, u = log x'e göre. Altta: u'daki Fourier dönüşümünün genliği; kesikli çizgiler ζ'nin ilk on sıfırı. `paper/fig/sekil2_psi_spektrum.py` ile üretildi.

**Resmin göstermediği.** Riemann hipotezi her sıfır için β = ½ der. Spektrum buna kördür. Aynı veriyi √x yerine x^θ'ya, 0,3 ile 0,99 arasında herhangi bir θ için bölmek, tepelerin hiçbirini birkaç yüzdelikten (0,0x) fazla kaydırmıyor: u'daki bir Fourier dönüşümü frekansları okur, genliğin üssünü değil. Üs, bir genliğin pencereler boyunca nasıl büyüdüğünden okunabilir, ama bu aralıkta yalnızca zayıf biçimde: 4. bölümdeki radikal toplamında 10⁸'e kadar, dört pencereyle, en güçlü dalga β = 0,49 ± 0,02 veriyor; β = 0,6 ile eklenen bir dalga ise 0,56 olarak dönüyor ve ½'den, gerçek ikinci ve üçüncü dalgalardan daha iyi ayrılmıyor (KS-20 deneyi). Daha kötüsü, √x'e bölmek β = ½'yi zaten *varsayıyor*. Sonlu bir hesap sıfırların var olduğunu ve dikey eksende nerede olduklarını gösterebilir; hangi dikey doğru üzerinde durduklarını gösteremez. Çünkü bu, ψ(x) − x'teki iptal hakkında bütün x'ler için bir ifadedir, ve sonlu bir aralık, doğrunun dışındaki bir sıfırın çok sonra ortaya çıkmasıyla tutarlıdır. İlk 10¹³ sıfır sayısal olarak kontrol edildi [Gourdon 2004], ve bu geri kalanlar hakkında hiçbir şey kanıtlamıyor. Sonlu cisimlerde ise Riemann hipotezinin karşılığı bir teorem, ve ispatı ölçümden değil geometriden geliyor [Weil 1948]; 7. bölüm buna dönüyor.

**3. bölümü yeniden üretmek.** Λ = μ ∗ log özdeşliği ve P(s) için Möbius formülü `code/s06_mobius_tersi.py` ile `code/s06_asal_zeta.py` dosyalarında sayısal olarak (10⁻¹⁵'e kadar) kontrol ediliyor; spektrum `code/s07_zeta_sifir_spektrum.py` (ilk altı sıfırı 0,05 içinde veriyor) ve `paper/fig/sekil2_psi_spektrum.py` (Şekil 2, on sıfır) dosyalarında; β'ya körlük `code/s07_theta_korlugu.py` dosyasında.

---

## 4. Radikal

3\. bölüm asalları, yani tablonun boşluklarını, çarpma liflerinin içinden okudu. Bu bölüm aynı türden ikinci bir soru soruyor, 6. bölümde önemli olacak bir soru: n'nin bir boşluk *olup olmadığı* değil, *hangi* boşluklardan yapıldığı. Cevap n'nin **radikali**, n'yi bölen farklı asalların çarpımı:

$$\operatorname{rad}(n) = \prod_{p \mid n} p, \qquad \operatorname{rad}(72) = \operatorname{rad}(2^3 \cdot 3^2) = 6.$$

Radikal üsleri unutur. n'nin boşlukların "gördüğü" kısmıdır, ve abc sanısı c'yi rad(abc) ile karşılaştırır. Burada ona ortalamada bakıyoruz.

**Ortalama radikal.** rad çarpımsal olduğu ve rad(p^k) = p olduğu için, Dirichlet serisinin ζ(s − 1) ile karşılaştırılabilen bir Euler çarpımı var:

$$\sum_{n \ge 1} \frac{\operatorname{rad}(n)}{n^{s}} = \prod_p \Big(1 + \frac{p^{1-s}}{1 - p^{-s}}\Big) = \zeta(s-1)\,G(s).$$

G(s) çarpanı Re s > 3/2 için yakınsar, ve s = 2'de Euler çarpanları 1 − 1/(p(p + 1)) olur. ζ(s − 1)'in s = 2'deki kutbu o zaman şunu verir:

$$\sum_{n \le x} \operatorname{rad}(n) \sim \frac{C}{2}\,x^2, \qquad C = \prod_p \Big(1 - \frac{1}{p(p+1)}\Big) \approx 0{,}704442.$$

Sayısal olarak x = 10⁷'de göreli hata 5·10⁻⁶. Bu türetmeyi aynı sabitle bir çevrimiçi notta bulduk, hakemli bir kaynakta bulamadık; standart yöntemle elde ediliyor [örneğin Tenenbaum 2015].

**Sıfırlar yarı yükseklikte geri geliyor.** G'deki bir sonraki çarpan 1/ζ(2s − 2). G(s) = H(s)/ζ(2s − 2) yazınca, H(s) daha sola kadar yakınsadığı için, G'nin kutupları 2s − 2 = ρ olan yerlerde, yani s = 1 + ρ/2'de. Riemann hipotezi altında bunlar s = 5/4 + iγ/2, ve 3. bölümdeki açık formülle aynı akıl yürütme, şu hata teriminin

$$E(x) = \sum_{n \le x} \operatorname{rad}(n) - \frac{C}{2}x^2$$

x^{5/4} cos((γ/2) log x − φ) dalgaları taşıdığını öngörüyor. Bu, bilinen bir mekanizmanın radikal karşılığı: karesiz sayılarda üreteç fonksiyonu ζ(s)/ζ(2s), ve sayma fonksiyonları ζ(2s)'nin sıfırlarını aynı biçimde taşıyor [örneğin Gorodetsky–Matomäki–Radziwiłł–Rodgers 2021].

**Ölçüm.** Şekil 3, E(x)/x^{5/4}'ün u = log x'teki spektrumunu gösteriyor; 10³ ≤ x ≤ 10⁸, çarpım tablosu eleğinden tam olarak hesaplandı. En büyük beş tepesi 7,060, 10,505, 12,483, 16,474 ve 18,793'te; γ₁/2, γ₂/2, γ₃/2, γ₅/2 ve γ₆/2'ye 0,022 içinde. Alttaki panel kontrol: rad(n)/n oranları rastgele karıştırıldıktan sonra, maliyet nedeniyle daha kısa x ≤ 10⁷ aralığında, aynı hesap. Bu, ortalamayı ve x² büyümesini koruyor, aritmetiği siliyor. Böyle 200 kopyanın hiçbirinde en büyük beş tepeden üçten fazlası bir γ_k/2'nin yakınında değildi; radikal toplamında beşi de yakınında. Bu sınama, 10⁸ penceresi ve kopyalar hesaplanmadan önce önkayda alındı (depodaki KS-14c deneyi).

![Şekil 3](../fig/figure3-tr.png)

*Şekil 3.* Üstte: E(x) = Σ_{n≤x} rad(n) − Cx²/2 olmak üzere E(x)/x^{5/4}'ün Fourier dönüşümünün göreli genliği, 10³ ≤ x ≤ 10⁸; kesikli çizgiler γ₁/2, …, γ₆/2'de. Altta: rad(n)/n karıştırılmış üç kopya, 10³ ≤ x ≤ 10⁷. `paper/fig/sekil3_radikal_spektrum.py` ile üretildi.

**Ne söylüyor, ne söylemiyor.** Radikaller, ortalamada, asalların spektrumunu yarı frekanslarda taşıyor. Bölümü buraya koymamızın nedeni bu: abc'nin konusu olan nicelik aynı tabloda ve aynı sıfırlar üzerinden görünüyor. Ama bir ortalama tek tek sayılar hakkında hiçbir şey söylemez. E(x)'in spektrumu, belirli bir c'nin rad(abc)'den çok büyük olup olmadığını söyleyemez; abc'nin bütün içeriği ise bu. Ölçümün iki sınırını da belirtmek gerekiyor. Sıfır kopyaları sinyalden daha çok dalgalanıyor (x^{5/4} yerine x^{3/2} gibi); yani kontrol, aritmetiksiz dalgalanmaların γ/2 ile hizalanmadığını gösteriyor, aynı büyüklükteki her alternatifin başarısız olacağını değil. Ve γ₄/2 ≈ 15,21 en büyük beş tepe arasında değil; Şekil 3, onun da orada olduğunu gösteriyor: altıncı tepe, birincinin yaklaşık dörtte biri yüksekliğinde. Genliğinin küçüklüğünün aritmetik bir nedeni var. s = 1 + ρ/2'deki rezidü her dalgaya 2\|ζ(ρ/2) H(1 + ρ/2)\| / (2\|ζ′(ρ)\| \|1 + ρ/2\|) genliğini veriyor; burada H_p(s) = 1 + p^{1−2s}/((1 − p^{−s})(1 + p^{1−s})). Ölçümden önce hesaplanan bu değerler ilk sekiz dalganın ölçülen genliklerini %3 içinde tuttu, ve γ₄ için tahmin edilen genlik ilk altısının en küçüğü (KS-18 deneyi).

**4. bölümü yeniden üretmek.** `code/tohum14c_radikal_spektrum_kontrol.py`; önkayıtlı protokolü ve sonuçları `audit/ks14c-*` altında. Kontrolü bir tasarım nedeniyle işlemeyen ilk koşu (depoda kayıtlı) `code/tohum14a_radikal_toplam_spektrum.py`.

---

## 5. Toplama lifleri

2–4\. bölümler çarpma liflerinde kaldı. Şimdi öteki aileye, A_s = {(i, j) : i + j = s} ters köşegenlerine dönüp 1. bölümün sorusunu soruyoruz: boşluklar onlarla nasıl kesişiyor? A_s'nin iki koordinatı da asal olan hücrelerinin sayısı

$$G(s) = \#\{(p, p') : p + p' = s,\ p, p' \text{ asal}\},$$

ve Goldbach sanısı, her çift s ≥ 4 için G(s) > 0 olduğu ifadesi. 4·10¹⁸'e kadar kontrol edildi [Oliveira e Silva–Herzog–Pardi 2014] ve açık. Bu bölüm çoğunlukla 3–4. bölümlerin yöntemlerinin neden ona ulaşmadığı hakkında.

**Kuyruklu yıldız ve açıklaması.** s'ye karşı çizildiğinde G(s) tek bir eğri değil, birkaç bant oluşturuyor: "Goldbach kuyruklu yıldızı" (Şekil 4a). Hardy ve Littlewood [Hardy–Littlewood 1923] hem büyüklüğü hem bantları öngördü:

$$G(s) \approx 2C_2 \prod_{\substack{p \mid s \\ p > 2}} \frac{p-1}{p-2} \int_2^{s-2} \frac{dt}{\log t \,\log(s-t)}, \qquad C_2 = \prod_{p > 2}\Big(1 - \frac{1}{(p-1)^2}\Big) \approx 0{,}6602.$$

s'yi bölen tek asallar üzerindeki çarpım, yani tekil seri, bantları yapan şey: 3'e bölünen bir s 2 çarpanı alır, 3'e ve 5'e bölünen 8/3, ve böyle devam eder. G(s)'yi bu tahmine bölmek kuyruklu yıldızı tek bir yatay buluta indiriyor (Şekil 4b). 1000 < s ≤ 20000 için oranın ortancası 0,955, ve değerlerin %98'i 0,83 ile 1,06 arasında; eksik çoğunlukla sayma kuralından geliyor. İntegrali doğru hesaplamak ortancayı yalnızca 0,971'e çıkarıyor; log p · log q ile ağırlıklandırılmış sayımın s çarpı tekil seriye oranının ortancası ise 0,998 (KS-18 deneyi). Tahmini HL(s) ile gösteriyoruz. Tahmin bir sanı, tek bir s için bile kanıtlanmadı; ama sayısal olarak kuyruklu yıldızda görünen her şeyi açıklıyor.

![Şekil 4](../fig/figure4-tr.png)

*Şekil 4.* (a) s ≤ 20000 çift sayıları için G(s). (b) Aynısı, Hardy–Littlewood tahminine bölünmüş; çizgi 1. (c) Satır ve sütunları 1 + η, 2 + η, … (η = 0,01) olan tablo, aynı birimle ölçülmüş: her hücrenin en yakın ızgara değerine uzaklığı, η(i + j − 1) + η² mod 1. Koyu bantlar ters köşegenler. `paper/fig/sekil4_toplama_lifi.py` ile üretildi.

**Toplama lifindeki sıfırlar.** 3. bölüm ζ'nin sıfırlarını, asal sayımını u = log x'te bir Fourier dönüşümünden geçirerek buldu. Fujii, Riemann hipotezini varsayarak, Goldbach sayısının *ortalamasının* sıfırlar üzerinden bir toplamla verilen ikincil bir terimi olduğunu gösterdi [Fujii 1991]: Λ ağırlıklarıyla Σ_{s≤N} R(s) − N²/2 ≈ −2 Σ_ρ N^{ρ+1}/(ρ(ρ+1)). Nedeni Σ_{s≤N} R(s) = ∫ ψ(N − t) dψ(t) formülünde görünüyor: ortalama ψ'nin her kopyasında doğrusal, bu yüzden açık formülün dalgaları olduğu gibi geçiyor. Aynı boru hattı 4·10⁶'ya kadar bu ortalamada en büyük beş tepenin beşini de γ₁, …, γ₅ üzerine koyuyor. Noktasal resim daha ince. Λ ağırlıkları ve 𝔖(s) = 2C₂ ∏_{p\|s, p>2} (p−1)/(p−2) olmak üzere s𝔖(s) ana terimiyle, R(s) − s𝔖(s) kalanı 4·10⁶'ya kadar en büyük beş tepesinin üçünü sıfırların yakınında, zayıf olarak gösteriyor (tepe/ortanca 4,9; ortalamada 24). Bu yazının önceki bir sürümü, ağırlıksız sayım ve kaba bir ana terimle orada hiçbir şey bildirmemişti; bu ölçümün yapay bir sonucuydu. Noktasal sinyal asalların kendi sinyalinden ibaret: kalanı ψ(s) − s'ye karşı uydurmak 4·10⁶'da 4,01, 4·10⁷'de 4,002 katsayısını veriyor, Fujii ortalamasının çift s'ler için öngördüğü 4'e karşı; 4(ψ(s) − s) çıkarılınca sıfırların yakınında tepe kalmıyor, aynı güç spektrumlu ama rastgele fazlı bir taklidi çıkarmak ise onları bırakıyor (KS-18, KS-19 deneyleri). Ama sinyal aralık büyüdükçe daha kolay görünmüyor: 4·10⁷'de yalnızca iki tepe sıfırların yakınında (tepe/ortanca 3,4), çünkü noktasal gürültü √s'den hızlı, sinyal ise √s gibi büyüyor (KS-24). Sıfırlar, çarpma yoluyla tanımlanmış olan asalların kendileri üzerinden giriyor; bu ölçümde toplama lifi onları yalnızca ψ üzerinden görüyor, ve onları istikrarlı biçimde gösteren şey ortalama.

**Çarpma lifinin içinde saklı toplama lifi.** 2\. bölüm, r, r + 1, r + 2, … satırlı kaydırılmış tablonun tam olarak r tamsayı olduğunda kendi üzerine kapandığını gösterdi. η küçük olmak üzere r = 1 + η alın. İki elemanın çarpımı ızgarayı şu kadar ıskalıyor:

$$(r + i - 1)(r + j - 1) - (r + m - 1) \equiv \eta(i + j - 1) + \eta^2 \pmod 1,$$

ve bu, birinci mertebede yalnızca i + j'ye bağlı. Yani tamsayıya yakın tablo, çarpımlarının ızgarayı ne kadar ıskaladığı üzerinden bakıldığında, toplama tablosu: çarpımların ızgaraya neredeyse düştüğü hücreler ters köşegenler boyunca, 1/η aralıklı bantlar oluşturuyor (Şekil 4c). Toplama lifine bu yeni bakışın, asal çiftleri hakkında kuyruklu yıldızın göstermediği bir şey göstermesini ummak cazip. Göstermiyor. Bant üyeliği yalnızca s'ye bağlı olduğu için, bir bant üzerindeki asal çiftlerin sayısı, bandın s değerleri üzerinden G(s)'lerin toplamı; ve beş η değeriyle yapılan önkayıtlı bir sınamada bantlar, Hardy–Littlewood formülünün o s'ler için zaten öngördüğünün ötesinde hiçbir şey taşımadı (depodaki KS-16 deneyi). η = 0,01'de bantlar üzerindeki asal çiftlerin ham payı tablo ortalamasından %9 yüksekti; her s kendi Hardy–Littlewood tahminiyle karşılaştırılınca bu fazlalık kayboluyor, çünkü bantlar 5'e bölünen, dolayısıyla tekil serisi daha büyük olan s ≈ 100k değerlerine düşüyor.

**1'in çevresinde çarpma neden toplamaya dönüşüyor.** Bantlar kaydırılmış tablonun bir rastlantısı değil. 1'e yakın sayılar için

$$(1 + \eta x)(1 + \eta y) = 1 + \eta(x + y) + \eta^2 xy,$$

yani η'da birinci mertebede çarpmak toplamaktır. Bu, 1. bölümdeki logaritmanın sonsuz küçük biçimi, log(1 + ηx) ≈ ηx: orada logaritma bütün tabloyu bir toplama tablosuna çeviriyordu; burada aynı şey yerel olarak, 1'in çevresinde oluyor. Bu, bir grubun birim elemanı çevresinde doğrusallaştırılmasıdır, Lie grubundan Lie cebirine geçiş; hiçbir yanı yeni değil. İki yapının yer değiştirmesi olarak da abartılmamalı. 2. bölümün tam çarpma kapanışı yalnızca r tamsayıyken geçerli ve r = 1 + η'da kayboluyor; yerine gelen toplama yapısı da yalnızca birinci mertebede ve mod 1 geçerli, η² terimleri onu bozuyor. Limitin gösterdiği bir simetri değil, bir doğrusallaştırma.

**İki lif neden karışmıyor.** 1\. bölümde belirtildiği gibi, hiçbir koordinat değişikliği bir nokta kümesini iki işlem için birden eşit aralıklı yapmaz. Erdős ve Szemerédi'nin bir teoremi bunu nicel hale getiriyor: sonlu bir A pozitif tamsayı kümesi için, sabit bir c₀ > 0 ile, A + A ve A · A'dan en az biri \|A\|^{1+c₀} büyüklüğünde [Erdős–Szemerédi 1983]. Goldbach, çarpma yoluyla tanımlanmış bir kümenin, asalların, toplama lifi hakkında bir şey soruyor. 3. bölümün analitik makinesi çarpma tarafında yaşıyor. Asallar hakkındaki toplama sorularının ana aracı olan elek yöntemleri ise bilinen bir engele, parite problemine çarpıyor: tek asal çarpanlı sayıları iki asal çarpanlı sayılardan ayıramıyorlar. Her büyük çift sayının, p′ bir asal ya da iki asalın çarpımı olmak üzere p + p′ biçiminde yazılabildiğini söyleyen Chen teoremi [Chen 1973], eleğin ulaşabildiği en yakın nokta.

**5. bölümü yeniden üretmek.** Spektrum karşılaştırması `code/tohum4_goldbach_spektrum.py` dosyasında (depodaki 04. yazı); moiré bantları, önkayıtlı protokolü ve kontrolüyle, `code/tohum16_moire_bantlari.py` ve `audit/ks16-*` altında.

---

## 6. Liflerin buluştuğu yer

Şimdiye kadarki sorular lif ailelerinden yalnızca birini sordu. abc sanısı ikisini birden soruyor. a + b = c olan, aralarında asal üç pozitif tamsayı alın. O zaman (a, b), A_c toplama lifinin bir hücresi; a, b ve c'nin her birinin de kendi çarpma yapısı var, radikaliyle özetlenmiş. Sanı, iki tür yapının birden uç olamayacağını söylüyor: c, rad(abc)'yi ancak nadiren aşabilir, ve hiçbir zaman çok aşamaz.

**Kalite.** Şunu yazın:

$$q(a, b, c) = \frac{\log c}{\log \operatorname{rad}(abc)}.$$

abc sanısı [Masser 1985; Oesterlé 1988], her ε > 0 için aralarında asal üçlülerden yalnızca sonlu tanesinin q > 1 + ε olduğunu söyler. Bilinen en yüksek kalite, q ≈ 1,6299, 2 + 3¹⁰·109 = 23⁵ üçlüsüne ait (Reyssat buldu). Deponun çarpım tablosu eleğiyle c ≤ 10⁴ olan 15.198.742 aralarında asal üçlünün hepsi incelendi: 121'inde q > 1, yani payları 8·10⁻⁶; en büyüğü q ≈ 1,568, 1 + 2·3⁷ = 5⁴·7 için. Yüksek kaliteli üçlüler kuvvetlerden yapılmış: bunlarda a, b, c'den en az ikisi çoğunlukla tekrarlanan asallardan oluşuyor. (Bu ifadenin önkayıtlı nicel bir biçimi, a = 1 olan üçlüler yüzünden %90 eşiğine karşı 22'de 19 ile kıl payı çürüdü; depo çürütmeyi saklıyor.)

**Polinom durumu bir teorem.** Tamsayıların yerine bir cisim üzerindeki polinomları koyun. Mason–Stothers teoremi [Stothers 1981; Mason 1984] şunu söyler: a, b, c aralarında asal ve türevlerinin hepsi birden sıfır değilken a + b = c ise

$$\max(\deg a, \deg b, \deg c) \le \deg \operatorname{rad}(abc) - 1.$$

Kalite dilinde, istisnasız ve ε'suz her zaman q < 1. İspat birkaç satır [Snyder 2000]. W = a′b − ab′ koyun. c′ = a′ + b′ olduğu için aynı W, a′c − ac′'ye ve b′c − bc′'ye de eşit. Bir π^k asal kuvveti a'yı bölüyorsa, π^{k−1} hem a'yı hem a′'yü, dolayısıyla W'yu böler; aynısı b için, ve W'nun ikinci biçimi üzerinden c için de geçerli. Yani abc / rad(abc) "kuvvetli kısmı" W'yu böler, ve dereceleri karşılaştırmak sınırı verir. Türevin iki özelliği kullanılıyor: onu çarpma liflerini görür kılan **Leibniz kuralı**, ve tek bir W'nun a, b ve c'nin üçüne birden hizmet etmesini sağlayan **toplamsallık**.

Şekil 5 farkı gösteriyor. 𝔽₂[t]'de, bütün dereceler 10'a kadar, türevi sıfır olmayan her aralarında asal üçlüde q < 1; en büyüğü 10/11. Teorem yalnızca kendi izin verdiği yerde bozuluyor: türevi karakteristik 2'de sıfır olan kare üçlülerinde. ℤ'de aynı niceliğin 1'in ötesine uzanan uzun bir kuyruğu var.

![Şekil 5](../fig/figure5-tr.png)

*Şekil 5.* Kalitenin dağılımı. Solda: c ≤ 10⁴ olan bütün aralarında asal a + b = c üçlüleri; kırmızı, q > 1 olan 121 üçlü. Sağda: 𝔽₂[t]'de derecesi en fazla 10 olan bütün aralarında asal a + b = c üçlüleri; mavi, türevi sıfır olmayanlar, hepsi 1'in altında; kırmızı, q = 4'e kadar çıkan kare üçlüleri. `paper/fig/sekil5_kalite.py` ile üretildi.

**Tablonun türev olarak sunduğu.** ℤ'de Leibniz kuralına uyan dönüşüm sıkıntısı yok. Her asala bir sayı olmak üzere w_p'lerin herhangi bir seçimi bir tane veriyor:

$$D(n) = n \sum_p v_p(n)\, w_p, \qquad D(mn) = D(m)\,n + m\,D(n).$$

1\. bölümün logaritmik koordinatlarında bu çok basit: D(n)/n, (v_p(n)) üs vektörünün, yani n'nin çarpma lifleri arasındaki konumunun doğrusal bir fonksiyonu. w_p = 1/p ile bu aritmetik türev, n′ = n Σ v_p(n)/p [Barbeau 1961; Ufnarovski–Åhlander 2003]. Hiçbirinde olmayan şey toplamsallık: ℤ'de Leibniz kuralına uyan tek toplamsal dönüşüm sıfır, çünkü toplamsallık D(n) = n·D(1) = 0'ı zorluyor. Yani ispatın c′ = a′ + b′'yü kullanan adımı kırılıyor, ve ölçülebilir bir miktarla kırılıyor. Δ = c′ − a′ − b′ yazın. O zaman

$$(a′b − ab′) − (a′c − ac′) = a\,\Delta,$$

ve c'nin kuvvetli kısmı ikinci Wronskian'ı bölüyor, ama genelde birinciyi bölmüyor. Depodaki deneyde c ≤ 10⁴ olan üçlülerin %99,993'ünde Δ ≠ 0, ve c'nin kuvvetli kısmının birinci Wronskian tarafından yakalanan payının ortancası 0 (𝔽₂[t]'de, pozitif kontrol olarak, aynı ölçüm 24.124 üçlünün hepsinde 1 veriyor). Kusur yüksek kaliteli üçlülerde yoğunlaşmıyor: \|a′\| + \|b′\| + \|c′\|'ye göre ölçüldüğünde ortancası kalite arttıkça biraz düşüyor, bütün üçlülerde 0,76'dan kalitesi 1,2'nin üstündekilerde 0,62'ye (KS-18 deneyi). Bozulan şey her yerde aynı. Kalitesi 1,568 olan 1 + 4374 = 4375'te, c = 5⁴·7'nin 5³ çarpanı Wronskian'a hiç girmiyor.

**Pasten'in türevleri.** Sabit bir türev işe yaramaz, ama her üçlü için ayrı seçilebilir. Pasten [Pasten 2022], w_p'lerin üçlüye bağlı olmasına ve değerlerini sabit sonlu bir kümeden almasına izin veriyor, toplamsallığı da yalnızca o üçlü için istiyor: değerler üzerinde tek bir doğrusal koşul. Böyle türevler Siegel lemmasıyla var, ve Pasten bunların büyüklüğünü abc'ye bağlıyor: onun ifadesiyle bir "küçük türevler sanısı" abc'yi gerektiriyor. Laniewski ve Müller [Laniewski–Müller 2026, hakemsiz], beş yüksek kaliteli üçlü için en küçük böyle türevi kaba kuvvetle hesapladı (Reyssat üçlüsü için büyüklüğü 601), ve a, b ya da c'nin türevinin her zaman c/rad(abc)'yi aştığını kanıtladı; dolayısıyla eşitsizlik ek bir tahmin olmadan kaliteyi sınırlamıyor. Beş değerin beşini de yeniden ürettik (depoda `code/pasten_turev.py`).

**Bu, iki lifi nerede bırakıyor.** Polinomlardaki ispat, iki life birden saygı gösteren tek bir nesne kullanıyor, türevi: Leibniz üzerinden çarpımsal, tanım gereği toplamsal. ℤ'de her aday çarpma liflerine saygı gösteriyor, ve eksik toplamsallığın bedeli tam olarak aΔ terimi. Bu, 2. bölümdeki temanın, indirgenemezlerin asal olduğunun ispatının çıkarmaya ihtiyaç duyduğu yerdeki temanın, en keskin biçimi. abc sanısı, böyle bir türevi olmayan tamsayıların yine de varmış gibi davranıp davranmadığını soruyor.

**Büyüklüğe karşı bölünebilirlik.** Bunların hepsinden eski ve en basit bir buluşma noktası daha var. Farklı p₁, …, p_k asallarına bölünen sıfırdan farklı bir N tamsayısı için p₁⋯p_k ≤ \|N\|, ve logaritma çarpımı toplama çeviriyor: log p₁ + … + log p_k ≤ log \|N\|. Bölünebilirlik çarpma lifi hakkında bir ifade; \|N\| ise N'nin doğru üzerindeki yeri, toplamanın yaşadığı yer. Chebyshev'in asallar için tahminleri bu türden karşılaştırmalardan geliyor [Chebyshev 1852]. Erdős'ün verdiği biçimde [Erdős 1932], (n, 2n] aralığındaki her asal merkezi binom katsayısı C(2n, n)'yi bölüyor, o da 4ⁿ'den küçük; dolayısıyla bu asallar üzerinden log p toplamı n log 4'ten küçük (KS-09 deneyinde her n ≤ 2000 ve n = 10 000 için tam sayılarla kontrol edildi). abc sanısı karşılaştırmayı öteki yönde istiyor: bölünebilirlik rad(abc) ≤ abc'yi bedavaya veriyor, sanı ise c'nin rad(abc)'yi ne kadar aşabileceğini soruyor. Aynı araç, ζ'nin sıfırları hakkındaki bir argümanın yakın zamanda duyurulan bir Lean biçimlendirmesinde de görünüyor; o argümanın stratejisi, kaynağı okunabildiği kadarıyla, ayrı bir okuyucu sayfasında anlatılıyor ([xinmurat.github.io/lean-ispat-anlatimi.html](https://xinmurat.github.io/lean-ispat-anlatimi.html)). Bu yazı o argüman hakkında bir değerlendirme yapmıyor.

**6. bölümü yeniden üretmek.** ℤ'de kalite: `code/tohum13_abc_kalite.py` (KS-13); 𝔽₂[t]'de (depoda 𝔽₃[t]'de de) Mason–Stothers: `code/tohum14b_mason_stothers.py` (KS-14b); toplamsallık kusuru ve yakalama oranı: `code/tohum15_tablo_turevi.py` (KS-15); Pasten türevleri: `code/pasten_turev.py`. Her deneyin önkayıtlı protokolü `audit/` altında.

---

## 7. Neden: eksik boyut

Bu yazıda görünen iki ispat, 6. bölümdeki Mason–Stothers ve 3. bölümün arkasındaki, sonlu cisimler üzerindeki eğriler için Riemann hipotezi, ikisi de fonksiyon cisimlerinde yaşıyor. Hiçbirinin ℤ'de bir karşılığı yok. Bu bölüm, tablonun diliyle, fonksiyon cismi ispatlarının sahip olup tamsayıların sahip olmadığı şeyi açıklıyor. Burada yeni bir şey yok, ve bir kısmı bir teorem değil bir program.

**Weil'in ispatı tabloyu kullanıyor.** Sonlu bir cisim üzerindeki bir C eğrisi için Riemann hipotezinin karşılığını Weil kanıtladı [Weil 1948]. İspat, eğrinin kendisiyle çarpımı olan C × C yüzeyinde geçiyor: satırları ve sütunları C'nin noktaları olan bir çarpım tablosu. Üzerinde iki eğri var, köşegen ve Frobenius dönüşümünün grafiği, ve sıfırlar üzerindeki sınır, bunların kesişim sayılarının bir pozitiflik özelliğinden geliyor (modern biçimiyle, yüzey üzerindeki Hodge indeks teoremi). İki bileşen bir çarpım ve onun köşegeni; 1. bölümdeki, karelerin tablonun köşegeninde durduğu aynı iki nesne. 3. bölümün ölçümle elde edemediği iptal, fonksiyon cisimlerinde bu yüzeyin geometrisinden geliyor.

**ℤ'de çarpım çöküyor.** Tamsayılar için C eğrisinin karşılığı Spec ℤ, ve onun kendisiyle çarpımı, şemaların çarpımının alınması gerektiği gibi ℤ taban halkası üzerinden alınınca, yine Spec ℤ:

$$\operatorname{Spec}\mathbb{Z} \times_{\operatorname{Spec}\mathbb{Z}} \operatorname{Spec}\mathbb{Z} = \operatorname{Spec}(\mathbb{Z} \otimes_{\mathbb{Z}} \mathbb{Z}) = \operatorname{Spec}\mathbb{Z}.$$

Çarpım bir boyut eklemiyor. Ortada ne bir yüzey var, ne içinde bir köşegen, ne de yapılacak bir kesişim kuramı. Aynı eksiklik 6. bölümde başka bir biçimde görünmüştü. Mason–Stothers bir d/dt türevine ihtiyaç duyuyor; bu türev var, çünkü bir fonksiyon cisminin altında bir k taban cismi var, ve k üzerindeki türevler toplamsal. Tamsayıların altında hiçbir şey yok: ℤ başlangıç halkası, ve "taban üzerinden" bir türev, ℤ'nin ℤ üzerinden bir türevi olmak zorunda, ki o da sıfır. Tablonun sunduğu her Leibniz dönüşümünün toplamsal olamamasının nedeni bu. İki eksiklik de tek bir olgudan geliyor, ℤ'nin başlangıç halkası olmasından: ℤ ⊗ ℤ = ℤ, dolayısıyla çarpım boyut eklemiyor; Kähler diferansiyelleri modülü Ω_{ℤ/ℤ} sıfır, dolayısıyla taban üzerinde toplamsal türev yok. Bu kesin anlamda eksik yüzey ile eksik türev, aynı eksik tabanın iki yüzü. Kısmi bir yerine koyma her seferde bir asal için var. Buium'un Fermat bölümü δ_p(n) = (n − n^p)/p açık bir düzeltmeye kadar toplamsal, ve p tekken a + b = c'de c'nin p-kısmını her seferde yakalıyor, oysa 6. bölümün aritmetik türevinin yakalama ortancası 0; p = 2'de ise her seferde başarısız (1,25 milyon durum kontrol edildi, KS-25 deneyi; lemma temel ve büyük olasılıkla biliniyor [Buium 2005]). Bütün asallara aynı anda hizmet eden bir türev, tam olarak eksik tabanın sağlayacağı şey.

**Tek elemanlı cisim.** ℤ'nin yine de daha derin bir taban, bir "tek elemanlı cisim" 𝔽₁ üzerinde bir eğri olması gerektiği fikri Tits'e uzanıyor [Tits 1957], ve Manin [Manin 1995], Deitmar [Deitmar 2005], Lorscheid [Lorscheid 2012], Connes ve Consani [Connes–Consani 2016] ve başkaları tarafından bir programa dönüştürüldü. Bu kuramların iki özelliği bu yazının resmiyle örtüşüyor. Birincisi, birçoğu yalnızca çarpma monoidinden başlıyor: Deitmar'ın 𝔽₁ üzerindeki şemaları monoidlerden kuruluyor, Connes ve Consani'nin "aritmetik site"si de tropik bir yapıyla ℕ^× çarpma yarıgrubu üzerine kuruluyor. Bizim dilimizle, çarpma liflerini tutup toplama liflerini bir kenara koyuyorlar, ve sonra toplamayı geri getirmenin bir yolunu bulmak zorunda kalıyorlar. Lorscheid'in blueprint'leri bunu, monoidin yanına hangi toplama ilişkilerinin geçerli olduğunu kaydederek yapıyor. İkincisi, "bir kez say"ın Möbius işaretlerine hiç ihtiyaç duymayan idempotent bir biçimi var, birleşim: orada 1 + 1 = 1; Boole yarıhalkası {0, 1} ve bu kuramların tropik yarıhalkaları o dünyada, "karakteristik bir"de yaşıyor. Orada hiçbir şey birbirini götürmüyor, çünkü çıkarma yok, ve bir iptal ifadesi olan Riemann hipotezi doğrudan yazılamıyor. Yapılar var ve veriyi taşıyorlar; teorem gelmedi.

**Mutlak shtuka.** Fonksiyon cisimlerinde bir araç daha var. Drinfeld'in shtuka'ları [Drinfeld 1974, 1987], Frobenius'un yalnızca bir çarpana etki ettiği, C × C gibi çarpımlar üzerindeki nesneler. Fonksiyon cisimleri için Langlands eşlemesinin motoru onlar [L. Lafforgue 2002; V. Lafforgue 2018]. ℤ için "mutlak" bir versiyon, Spec ℤ ×_{𝔽₁} Spec ℤ üzerinde bir shtuka, yukarıda çöken çarpımın 𝔽₁ üzerinden alındığında ikinci bir boyutu olmasını gerektiriyor. Bu bir inşa değil bir umut, ve önerileri taramaya çalışmıyoruz. Ama bu yazının arkasındaki çalışmayı başlatan sorunun tam biçimi: tamsayılar, çarpım tablosunun iki lifinin tek bir doğru üzerindeki iki uyumsuz yapı yerine iki koordinat olacağı, daha zengin, iki boyutlu bir nesnenin "gölgesi" mi? 9. bölüm aynı noktanın topolojik bir sınamasını yapıyor: çarpım tablosunun delikleri sayılabiliyor, ama onlara hiçbir şey etki etmiyor (Şekil 15).

**Harita, tek bir resimde.** Bölümleri bir araya toplarsak (son iki satırı 8. ve 9. bölümler ekliyor):

| Tabloya sorulan soru | Klasik cevap | Bölüm |
|---|---|---|
| Çarpma liflerinin boşlukları nerede? | Asallar; Sundaram; indirgenemez ile asal | 1, 2 |
| Lifler ortalamada ne kadar büyük? | Dirichlet'nin hiperbolü; Erdős–Ford | 1 |
| Boşlukları lif sayımlarından nasıl okuruz? | Möbius tersi; Euler çarpımı; açık formül; ζ'nin sıfırları | 3 |
| Bir sayı, ortalamada, hangi boşluklardan yapılıyor? | Σ rad(n) ~ Cx²/2; γ/2'de sıfırlar | 4 |
| Boşluklar toplama lifleriyle nasıl kesişiyor? | Goldbach; Hardy–Littlewood; sıfırlar ortalamada (Fujii), noktasal olarak yalnızca ψ üzerinden | 5 |
| İki lif birden tek bir üçlüyü nasıl kısıtlıyor? | abc; fonksiyon cisimlerinde Mason–Stothers; Pasten | 6 |
| İspatlar neden yalnızca fonksiyon cisimlerinde var? | C × C ve türev; Spec ℤ'nin ikinci boyutu yok; 𝔽₁ | 7 |
| Desen merdivenin üst basamaklarında da tekrarlanıyor mu? | Çift korelasyon: rampa asallardan, plato asal çiftlerinden; toplama tarafı yalnızca fazladan bir değişken üzerinden ortalama alınan yerde çözülmüş | 8 |
| Bükülme nereye gidiyor? | Koordinatlar; Fermat bölümleri; S-birim denklemi; çarpma ızgarasında tek bir eğri olarak toplama; etki edilmeyen delikler; ölçülebilen ama henüz açıklanmamış bir pozitiflik | 9 |

Her satır klasik. Tablonun eklediği şey, hepsinin aynı nesne hakkında sorular olması, ve zor olanların aynı nedenle zor olması: tamsayılar iki yapı taşıyor, ve hiçbir tek koordinat ikisini birden aynı anda öteleme yapmıyor.


## 8. Merdivende iki lif

Bu yazının arkasındaki depo aynı malzemeyi yedi basamaklı bir merdiven olarak düzenliyor. Her basamak, bir alttakinin "bunu ne üretir?" sorusuyla elde ediliyor: çarpım (bölen fonksiyonu d(n)), faz (u = log x'te Fourier analizi), sıfırların istatistiği (torus ve rastgele matrisler), sıfır kümesinin kendisi, özdeğerleri sıfırlar olacak bir operatör (Hilbert–Pólya), L-fonksiyonu aileleri (Katz–Sarnak) ve Langlands programı. 1–4. bölümler bu merdiveni çarpma lifi boyunca tırmandı. Burada her basamakta toplama lifinin neye karşılık geldiğini soruyoruz.

| Basamak | Çarpma tarafı | Toplama tarafının karşılığı | Durum |
|---|---|---|---|
| Çarpım | Bölen fonksiyonu d(n); küçültülmüş tablonun boşlukları olarak asallar (§1–2) | Toplama lifleri A_s ve Goldbach sayısı G(s) (§5) | İkisi de temel; tablonun kendisinde buluşuyorlar |
| Faz | Açık formül; spektrumdaki sıfırlar (§3) | Hardy–Littlewood daire yöntemi | Klasik; Goldbach'ın ana aracı |
| Sıfır istatistiği | Montgomery'nin çift korelasyonu | p, p + h asal çiftleri için Hardy–Littlewood | Sezgisel bağ (Bogomolny–Keating); aşağıda gösteriliyor |
| Sıfır kümesi | ψ(x)'teki dalgalar | Goldbach sayısının ortalamasındaki sıfırlar (Fujii, §5) | RH altında teorem |
| Operatör | Özdeğerleri sıfırlar olan öz-eşlenik bir operatör | ℤ/N üzerinde Λ ile konvolüsyon, toplamsal karakterlerle köşegenleşiyor; spektrumu tekil seri | Toplama tarafı klasik (%0,05 içinde ölçüldü, KS-26); çarpma operatörü bilinmiyor |
| Aile | Katz–Sarnak simetri tipleri | Toplamsal ve çarpımsal karakterleri karıştıran üstel toplamlar | Sonlu cisimlerde tam [Deligne 1980]; ℤ'de değil |
| Langlands | L-fonksiyonları ve işlevsellik | Kaydırılmış konvolüsyon toplamları; Kuznetsov formülüyle Kloosterman toplamlarının toplamları | Kısmi; ikili Goldbach dışarıda |

**Sıfırlar arasında liflerin buluştuğu yer.** Montgomery [Montgomery 1973], Riemann hipotezini varsayarak, sıfırların çift korelasyonunu Fourier dönüşümü olan form faktörü F(α) üzerinden \|α\| < 1 için hesapladı, gerisini de sanı olarak ortaya koydu. Bu aralıkta hesap asalları tek tek kullanıyor: "köşegen" terim, yani çarpma lifi hakkında bir ifade. \|α\| ≥ 1 için F(α) = 1 olduğunu öne sürdü; bu, teoremiyle birlikte rastgele Hermitsel matrislerin (GUE) özdeğerlerinin çift korelasyonunu, 1 − (sin πu/πu)²'yi veriyor. Bogomolny ve Keating [Bogomolny–Keating 1996], eksik parçanın p ve p + h asal çiftleri için Hardy–Littlewood sanısından, sezgisel olarak, çıktığını gösterdi. O sanı, tablodaki öteki doğru ailesinin, j − i = h farkının lifleri hakkında bir ifade, ve tekil serisi Goldbach'ınkiyle aynı biçimde. Yani form faktörünün platosu, asallar hakkındaki bir toplama sorusunun sıfırların istatistiğine girdiği yer. Goldston ve Montgomery [Goldston–Montgomery 1987] bunun bir yönünü kesinleştirdi: Riemann hipotezi altında Montgomery'nin sanısı, kısa aralıklardaki asalların varyansı için bir tahmine denk.

Şekil 6, 0 < γ ≤ 20 000 aralığındaki 22 491 sıfır için iki parçayı da gösteriyor; sıfırlar Riemann–Siegel formülüyle hesaplandı ve tam sıfır sayımıyla karşılaştırıldı (KS-17 deneyi; protokolü ve geçme eşikleri çalıştırmadan önce sabitlendi). (a) paneli: ortalama aralık biriminde ölçülen çift korelasyon GUE eğrisini izliyor (ortalama mutlak sapma 0,029), bağımsız noktaların 1 değerini değil (sapma 0,176). (b) paneli: form faktörü K(τ) = τ rampası boyunca yükseliyor, sonra 1'de kalıyor (1,2 ≤ τ ≤ 2,5'te ortalama 1,009); gri kareler aynı istatistiğin on rastgele GUE matrisi için değerleri. En büyük sapmalar τ = 1'in hemen üstünde. Düşük yükseklikte bu türden düzeltmeler biliniyor [Bogomolny–Keating 1996], ama biz bunları sınamadık. Bunların hepsini Odlyzko [Odlyzko 1987] çok daha yukarıda sayısal olarak buldu, ve hiçbiri yeni değil; merdivenin eklediği, bunun nereye konacağı. Rampa asallardan teker teker, plato asal çiftlerinden geliyor; bu çiftler 1. bölümün A_s toplama liflerinde değil, j − i = h fark doğrularında sayılıyor, Goldbach'la yalnızca tekil seriyi paylaşan üçüncü bir aile; ikisi arasında bildiğimiz tek yol bir sanıdan geçiyor.

![Şekil 6](../fig/figure6-tr.png)

*Şekil 6.* (a) 0 < γ ≤ 20 000 aralığındaki ζ sıfırlarının çift korelasyonu (çubuklar); GUE tahmini 1 − (sin πu/πu)² (kırmızı) ve bağımsız noktalar (kesikli) ile. (b) Form faktörü K(τ) = N⁻¹\|Σ e^{2πiτx_n}\|², 0,05 genişliğinde bölmelerde ortalanmış; sıfırlar (mavi) ve on GUE matrisi (gri). τ < 1 rampası asallardan tek tek geliyor; τ > 1 platosu, Hardy–Littlewood asal çifti sanısından türetilen kısım. `code/tohum17_cift_korelasyon.py` çıktısından `paper/fig/sekil6_cift_korelasyon.py` ile üretildi.

**Öteki basamaklar.** Operatör basamağında roller tersine dönüyor. Aynı Λ iki konvolüsyon operatörü tanımlıyor. Dirichlet konvolüsyonu n^{−s} çarpımsal karakterleriyle köşegenleşiyor, tekillikleri sıfırlar; özdeğerleri sıfırlar olan öz-eşlenik bir operatör ise hâlâ bilinmiyor, ve Berry ile Keating'in H = xp önerisi [Berry–Keating 1999] bir kılavuz, bir inşa değil. ℤ/N üzerindeki toplamsal konvolüsyon toplamsal karakterlerle köşegenleşiyor, spektrumu da daire yönteminin üstel toplamı: ℤ/2²⁴ üzerinde en büyük yirmi değeri q ≤ 10 olan a/q kesirlerinde, büyüklükleri \|μ(q)\|/φ(q) çarpı Dirichlet çekirdeğine %0,05 içinde uyuyor (KS-26 deneyi). Yani toplama hücresi klasik olan; boş hücre çarpma operatörü. Benzetmenin bir sınırı var: toplamsal operatör öz-eşlenik değil ve spektrumu bir sıfırlar kümesi değil. Toplama lifi kendi başına bir rastgele matris operatörü de vermiyor: 4000 boyutlu gerçek simetrik 1_{a+b asal} matrisinin aralıkları Poisson benzeri (ortalama oran 0,394), yirmi Cramér modelinden ayırt edilemez (0,374–0,405) ve GOE ile GUE'den uzak (KS-27 deneyi). Çarpma kesiti de aynı davranıyor: 1 ≤ i, j ≤ 4000 üzerinde Λ ile Dirichlet konvolüsyonunun simetrik hali 0,503 ortalama oran veriyor; bu önce Cramér kontrollerine göre bir fazlalık gibi göründü (z = 2,6, KS-29), ama kontroller de ağırlıklarını Λ gibi asal kuvvetlerinde tekrarlayınca aralığın içine düştü (z = 1,8, KS-30). Verinin verdiği şey bir operatör değil, bir ölçüm aracı: (ψ(e^u) − e^u)e^{−u/2} sinyalinin kaydırma operatörüne 10⁷'ye kadar uydurulan bir matrix pencil, ilk sıfırlar için β ≈ ½'yi yaklaşık 0,01 içinde okuyor ve eklenen β = 0,6'lık çizgi dışı bir sıfırı 0,599 olarak geri buluyor (KS-28 deneyi). Üniterliği ölçüyor; kanıtlamıyor. Aile basamağında karşılık tam, ama yalnızca sonlu cisimlerde: orada bir toplamsal ve bir çarpımsal karakteri karıştıran toplamlar Deligne teoremiyle [Deligne 1980] denetleniyor, Katz ve Sarnak'ın aileleri [Katz–Sarnak 1999] de aynı kohomoloji üzerine kurulu. En üst basamakta Kuznetsov formülü [Kuznetsov 1981], bir toplama nesnesi olan Kloosterman toplamlarının toplamlarını otomorf formların spektral verisine çeviriyor, ve Σ a(n)a(n + h) kaydırılmış toplamları toplamsal kaymaların standart giriş yolu. Bunların hiçbiri ikili Goldbach problemine ulaşmıyor.

**Desen.** Her basamakta çarpma tarafı bir programa dönüşmüş. Önceki bir taslak, toplama tarafının ancak ikinci bir *geometrik* boyutun bulunduğu yerde dolduğunu söylüyordu. Bu, faz basamağında yanlış: daire yöntemi üç asal için eksiksiz bir program, ve üçlü Goldbach ℤ üzerinde koşulsuz bir teorem (bütün büyük tek sayılar için [Vinogradov 1937]; 5'ten büyük her tek sayı için [Helfgott 2013]), ortada hiçbir yüzey yokken. Önceden sabitlenmiş ölçütlerle yazıldığında (depoda `audit/ok01-madde6-merdiven-olcutu.md`), tablo başka bir çizgiyi destekliyor. Toplama tarafı tam olarak fazladan bir değişken üzerinden ortalama alınan yerde çözülmüş: üçlü Goldbach'ta üçüncü asal, Fujii teoreminde s üzerinden toplam, sonlu cisimlerde aile parametresi. Tek bir toplama lifinde kalan her ifade açık ya da sezgisel: ikili Goldbach, sabit bir h kayması için plato. Chen teoremi sınır durumu; noktasal, ama bedelini bir asalı neredeyse-asalla değiştirerek ödüyor. KS-19 ve KS-24 deneyleri aynı çizgiyi sayısal olarak gösteriyor: sıfırlar s üzerinden ortalamada temiz, noktasal olarak ise yalnızca ψ'nin görüntüsü ve aralık büyüdükçe gürültüye gömülüyor. Bu, tablonun yazarı tarafından yapılmış bir okuma, bir teorem değil; ℤ üzerinde tek bir toplama lifindeki herhangi bir noktasal ifadenin koşulsuz kanıtı, büyük s için ikili Goldbach da dahil, onu çürütür. Bu tür kanıtların bilinen teknik engeli elek kuramının parite engeli; bu okumayla ilişkisini incelemedik.

## 9. Bükülme nereye gidiyor

Bu bölüm, sonraki deneylerin ve okur için hazırlanan anlatım sayfasındaki şekillerin 1. ve 7. bölümlere eklediklerini topluyor. İçindekilerin hiçbiri yeni bir teorem değil. Eklediği şey, zorluğun nerede durduğuna dair daha keskin bir ifade.

**Bükülme ortadan kalkmıyor, yer değiştiriyor.** 1. bölümde, olağan koordinatların toplamayı, logaritmik koordinatların ise çarpmayı bir ötelemeye çevirdiğini not etmiştik. İki ayrı koordinat sistemi daha aynı deseni doğruluyor. (s, n) = (i + j, ij) koordinatlarında iki lif ailesi de düz çizgi, ama hücreler artık bir ızgara oluşturmuyor. Tablo köşegen boyunca katlanıyor, ve bir toplama lifi boyunca bir adım n'yi bulunulan yere bağlı bir miktar kadar değiştiriyor. Üs koordinatlarında 2^a·3^b·… sayısı (a, b, …) noktasında duruyor. Orada çarpma, her asal için ayrı bir eksen boyunca bir öteleme. Olağan logaritma ve her asalın Fermat bölümü bu uzayın düz izdüşümleri. Toplama ise orada yalnızca dağınık noktalarda ayakta kalıyor. 2 ve 3'ten yapılmış sayılar arasında ortak çarpanı olmayan tam dört x + y = z toplamı var: 1 + 1 = 2, 1 + 2 = 3, 1 + 3 = 4 ve 1 + 8 = 9. 2 asalı olmadan hiç yok, çünkü tek artı tek çifttir. Daha çok asalla bu toplamların sayısı artıyor ama yine sonlu kalıyor; bu, klasik S-birim denklemi. Bu toplamlar aynı zamanda 6. bölümdeki en yüksek kaliteli abc üçlülerinin kaynağı; örneğin 3 + 125 = 128'in kalitesi 1,43. Denediğimiz her koordinat bir işlemi ötekinin pahasına düzleştiriyor; bedel eğrilerde, ızgarada ya da dağınık noktalarda ödeniyor.

![Şekil 7](../fig/explainer-three-coordinates-tr.png)

*Şekil 7.* i, j ≤ 13 hücreleri üç koordinatta; toplama lifi i + j = 14 (mavi) ve çarpma lifi ij = 12 (kırmızı). Olağan: toplama düz. Logaritmik: çarpma düz, ızgara sıkışıyor. (s, n) = (i + j, ij): iki lif de düz çizgi, köşegen s² = 4n parabolüne katlanıyor, toplama lifi boyunca adımlar n'yi +11, +9, +7, … kadar değiştiriyor. `paper/fig/sekil_anlatim_uc_koordinat.py` ile üretildi.

![Şekil 8](../fig/explainer-s-units-tr.png)

*Şekil 8.* 2^a·3^b sayıları için üs koordinatları. Sol: 6 ile çarpmak (1, 1) adımı, 101'in Fermat bölümü bir düzlem dalgası. Sağ: ortak çarpanı olmayan x + y = z toplamları yalnızca 1 + 1 = 2, 1 + 2 = 3, 1 + 3 = 4 ve 1 + 8 = 9 (kalın); ince çizgiler aynı toplamların 6, 36, 216 ve 1296 ile çarpılmışı. Kod listeyi a < 36, b < 24 için denetliyor. `paper/fig/sekil_anlatim_s_birim.py` ile üretildi.

**Kaba istatistikler asalları değil, bir çarpma yapısını görüyor.** Önceden kaydedilmiş birkaç deney, liflerden kurulan bir matrisin ya da tablonun gerçek asalların izini taşıyıp taşımadığını sordu.
Hiçbiri bulamadı. Asalların Hankel matrisi, Λ'nın simetrikleştirilmiş Dirichlet kesiti, rastgele Beurling asallarından kurulan tablolar ve asal çiftlerinin Fermat bölümleri rastgele modellerine benziyor; bunun dışında bir sınırda çürütme (KS-33) ve eşlemeden sonra kalan küçük bir artık (KS-30) var. Liste yöntem notunda.

Sıfırları gören araçlar başka türden: açık formül ve ortalamalar (3–5. bölümler), spektrumu tekil seri olan toplamsal konvolüsyon operatörü (KS-26), ve asal sinyalinin kaydırma operatörü (KS-28). Asalların kimliği tablonun ince yapısında duruyor, basit spektral istatistiklerin çözebildiği düzeyin altında.

![Şekil 9](../fig/explainer-fermat-quotient-tr.png)

*Şekil 9.* Fermat bölümleri q_p(i) = (i^(p−1) − 1)/p mod p. Sol: i ≤ 120, p ≤ 400 asalları; her satır mod p'de bir logaritma, satırlar birlikte gürültü gibi görünüyor. Sağ: p ≤ 4000 için q_p(2)/p; düzgün dağılıyor, yalnızca Wieferich asalları 1093 ve 3511'de sıfır. Kod q_p(ab) ≡ q_p(a) + q_p(b) kuralını denetliyor. `paper/fig/sekil_anlatim_fermat.py` ile üretildi.

**Eksik boyut tek cümlede.** Weil'in kanıtı C × C üzerinde birbirinden ayrı iki nesneye ihtiyaç duyar, köşegen ve Frobenius'un grafiği, ve ikisinin kesişimini sayar. Tamsayılarda Fermat'nın küçük teoremi i^p ≡ i (mod p) verir. Yani mod p'de Frobenius her hücreyi yerinde bırakır ve grafiği köşegenin üstüne düşer. İkisini ayıran şey Fermat bölümü (i^p − i)/p. Bu, 7. bölümdeki Buium'un p-türevi, ve her seferinde tek bir asal için var. Her p için bir logaritma, q_p(ab) ≡ q_p(a) + q_p(b) (mod p), ama farklı asalların logaritmaları birbirine bağlanmıyor. Üs koordinatlarında görülen tekrar gerçekten üçüncü bir yön. O yön bir toplamın ortak çarpanı, yani yine çarpmanın kendisi (Şekil 10). Bu yazının terimleriyle eksik boyut şu olurdu: çarpmadan bağımsız, bütün asalların logaritmalarının tek bir nesne olduğu ikinci bir aritmetik yön. 7. bölümde anılan programların aradığı nesne bu. Tablo onu vermiyor. Tablonun gösterdiği, elementer yollarla, denemelerimizin her birinin tam bu noktada durduğu.

![Şekil 10](../fig/explainer-s-unit-scale-tr.png)

*Şekil 10.* Sol: {2, 3} için her toplam dört türden biri çarpı bir 2^u·3^v ortak çarpanı; Şekil 8'deki kopyalar bir kafesi dolduruyor, tekrar fraktal değil periyodik. Sağ: ortak çarpan bölününce her kopya x/z + y/z = 1 doğrusu üzerinde birkaç x/z noktasından birine düşüyor; {2, 3} ve {2, 3, 5} için (10⁹'a kadar 17 toplam bulundu). `paper/fig/sekil_anlatim_s_birim_aileler.py` ile üretildi.

Bu doğruya ikinci bir eksen, log z, verince her nokta yeniden bir kopya sütununa açılıyor (Şekil 11). Toplama ve çarpma ayrı eksenlere oturuyor, ama dengesiz biçimde. Her sütunda ortak çarpanla çarpmak düz bir adım ve değerler birbirine yaklaşıyor: logaritmik koordinatın sıkışan ızgarası. Yatayda ise yalnızca toplamanın izin verdiği birkaç konum var, ve kaç asal kullanılırsa kullanılsın sayıları sonlu kalıyor. Yukarıda tarif edilen türden ikinci bir aritmetik yön, yatay ekseni dikey eksen kadar dolu yapardı. Aradaki farkı iki sayım ölçüyor. İlk k asalla, k = 2, …, 6, ortak çarpanı olmayan toplamların sayısı 4, 17, 63, 190 ve 545; z için sınır 10¹⁰'dan 10¹¹'e çıkarılınca değişmiyor. Büyüme yavaşlayarak artıyor: log N(k)/k sırasıyla 0,69, 0,94, 1,04, 1,05, 1,05; önceden kaydedilen doğrusal model çürüdü, ve bu beş noktada her yeni asal çarpma tarafına bütün bir eksen eklerken toplama tarafına yalnızca yaklaşık üç kat sütun ekliyor (KS-36 deneyi). Öbür yönde, 10⁷'ye kadarki 664 576 asal boyunca 2'nin ve 3'ün Fermat bölümleri bağımsız, düzgün dağılmış rastgele yürüyüşler gibi davranıyor: birikmiyorlar, ve iki sütun birbirinden bağımsız (KS-35 deneyi).

![Şekil 11](../fig/explainer-projective-log-tr.png)

*Şekil 11.* {2, 3} için: yatayda x/z, dikeyde log z. Dört toplamın her kopyası birkaç dikey sütundan birinde. Ortak çarpan her sütunda yukarı doğru büyüyor ve noktalar sıklaşıyor; sütunların sayısı hiç artmıyor. `paper/fig/sekil_anlatim_izdusum_log.py` ile üretildi.

Oranı da logaritmik ölçeğe koymak, h = log(y/x), bu bölümün en yalın biçimini veriyor (Şekil 12). İki eksen de u·log 2 + v·log 3 değerlerini alıyor, yani logaritmik koordinatın sıkışan ızgarası iki yönde birden, ve çarpma bu ızgaranın içinde bir öteleme. Toplama tek bir sabit eğriye dönüşüyor: x + y = z, x'e bölününce log(z/x) = log(1 + e^h) oluyor. Bir çözüm, eğrinin tam üstünde duran bir ızgara noktası. log 3 / log 2 irrasyonel olduğu için ızgara değerleri yoğun, ve eğri pek çok ızgara noktasının çok yakınından geçiyor, ama yalnızca dördüne tam isabet ediyor. Böyle bir eğrinin ızgarayı ne kadar yakından ıskalayabileceği Baker'ın logaritmalarda doğrusal formlar kuramının konusu; S-birim denkleminin sonluluğuna giden bilinen yol bu. Burada yalnızca bir işaret olarak anıyoruz, kullanmıyoruz. Bu koordinatta 1. bölümün bulduğu bükülme tek bir eğri: log(1 + e^h).

![Şekil 12](../fig/explainer-log-log-tr.png)

*Şekil 12.* İki eksen de logaritmik; 2 ve 3'ten yapılmış oranlar için (\|u\|, \|v\| ≤ 12). Gri: u·log 2 + v·log 3 ızgarası. Mavi: log(z/x) = log(1 + e^h) eğrisi, yani x + y = z. Kırmızı: dört tam isabet 1 + 1 = 2, 1 + 2 = 3, 1 + 3 = 4 ve 1 + 8 = 9, tam kesirlerle denetlendi. Turuncu: bu pencerede 0,004'ten yakın 8 ıska. `paper/fig/sekil_anlatim_log_log.py` ile üretildi.

Eğriyi daha uzağa izlemek (Şekil 13) abc sanısının bu koordinattaki yerini gösteriyor. h büyüdükçe eğri log(z/x) = h köşegenine log(1 + e^−h) ≈ e^−h uzaklıkla yaklaşıyor; yani uzaktaki bir isabet y ile z'nin çok yakın olması demek: 8 ile 9, 2400 ile 2401, 4374 ile 4375. Bunlar en yüksek kaliteli üçlüler. 2, 3, 5 ve 7 asallarıyla z = 10¹⁰'a kadar 63 isabet var; en uzağı h = 8,38'de (1 + 4374 = 4375, kalite 1,568), ve bu aralıkta ondan ötesi yok. Uzakta eğri köşegene üstel hızla yaklaşıyor, birkaç asaldan yapılmış oranlar ise 1'e daha yavaş yaklaşıyor; ikinci ifadeyi Baker kuramı kesinleştiriyor. Boş kalan uzak kol, bu yarışın sonlu bir aralıkta görünüşü. Uzaklık yüksek kalite için gerekli ama yeterli değil: 3 + 125 = 128, radikali küçük olduğu için h = 3,73'te 1,43'e ulaşıyor.

![Şekil 13](../fig/explainer-far-branch-tr.png)

*Şekil 13.* {2, 3, 5, 7} için uzak kol, z ≤ 10¹⁰: 63 tam isabetin hepsi, abc kalitesine göre renkli. Sol: köşegenle birlikte log(z/x), h'ye karşı. Sağ: köşegene uzaklık log ölçekte; log(1 + e^−h) eğrisi burada neredeyse düz. `paper/fig/sekil_anlatim_uzak_kol.py` ile üretildi; KS-36'nın sayım fonksiyonunu kullanıyor.

Aynı resim 𝔽₂[t] üzerinde türevin ne yaptığını gösteriyor (Şekil 14, KS-37 deneyi). 2, 3, 5 ve 7'nin yerine ilk dört indirgenemez polinomu, t, t + 1, t² + t + 1 ve t³ + t + 1'i alıp h'yi dereceyle ölçelim. İlkel çözümler, yani türevlerinin hepsi sıfır olmayanlar, 28 tane (ℤ'de 63). Hepsinin kalitesi 1'in altında, ve hepsi h ≤ 5'te; bu sınırı S'deki dereceler koyuyor, Mason–Stothers'ın istediği gibi. Daha uzaktaki her nokta bir Frobenius kopyası (a, b, c)^(2^m): türevi sıfır olan bir kare, kalitesi aslınınkinin 2^m katı. Yani 𝔽₂[t]'de uzak kolu türev kapatıyor, ve onu yalnızca türevi öldüren Frobenius yeniden açıyor. ℤ'de ikisi de yok: kol açık, ve isabetlerini açıklayan bir mekanizma yok. 7. bölümün diliyle, eksik boyutun etki edeceği yer burası. Karşılaştırma bu okumayla tutarlı; böyle bir boyutun var olduğunu göstermiyor. Bir sonraki kontrol (KS-38) duvarın yerini buluyor: t ↦ 1/t dönüşümü sonsuzdaki yerle t'nin yerini değiştiriyor, 28 ilkel çözümü aynı projektif kaliteyle karşı polinomların çözümlerine birebir taşıyor, ve uzak kolu t-adik yakınlığa çeviriyor. 𝔽₂[t]'de duvar, Mason eşitsizliğinin ∞'u herhangi bir asal gibi saymasından geliyor; ℤ'de arşimet yerini taşıyan bir simetri yok, dolayısıyla türevin rolünü üstlenecek bir araç o yeri asallarla aynı düzeyde saymak zorunda. ℤ'nin kendisinde tek bir istatistik onu zaten böyle sayıyor. Her S-birim çözümü için her yere yakınlığını alalım: bir asalda xyz'yi bölen p kuvveti, ∞'da uzak kol boyunca log(z/min(x, y)) derinliği. Bu yakınlıkların ölçekten bağımsız saçılımı, ilk sekiz asal boyunca log p'ye karşı düz bir çizgiye düşüyor, ve ∞ küçük asalların arasına, 2 ile 3'ün yakınına düşüyor (KS-45, 10⁹'a kadar 3648 çözüm; desen önce KS-44 koşusundan sonra görüldü, sonra yeni veride önceden kaydedildi). 2 asalı tek asalların çizgisinden ayrılıyor gibi görünmüştü, ama rastgele aralarında asal üçlüler de aynısını yapıyor: saçılım 1/√p gibi davranıyor, bu da log p'ye karşı eğri, dolayısıyla düz bir çizgi S-birimler olmadan da 2'yi işaretliyor (KS-46). Böyle bir taban ∞ dahil her yerden çıkarılınca ∞ küçük asalların arasında kalıyor, ama kesin konumu seçilen tabana bağlı (KS-47, KS-48). Nedeni sade: rastgele üçlülerde ∞ dahil her yer yakınlığı aynı üstel yasayla, kendi tamlanışının Haar ölçüsüyle ölçüyor; ∞'un tek farkı sürekli olması ve log 2'den başlaması (KS-49). S-birim çözümlerinde de yasa bütün yerlerde ortak, sönüm hızı yaklaşık yarıya iniyor. Bu bir teorem değil, tek bir istatistik; ama KS-38 ile uyumlu: arşimet yeri küçük bir asal gibi davranıyor.

![Şekil 14](../fig/explainer-far-branch-z-f2-tr.png)

*Şekil 14.* ℤ ve 𝔽₂[t] üzerinde uzak kol, kaliteye karşı h. Sol: {2, 3, 5, 7} için 10¹⁰'a kadar 63 isabet (KS-36). Sağ: {t, t + 1, t² + t + 1, t³ + t + 1} için 24. dereceye kadar 28 ilkel çözüm (mavi, hepsi kalite 1'in altında) ve Frobenius kopyaları (gri). `paper/fig/sekil_anlatim_z_f2.py` ile üretildi; tahminler KS-37 olarak önceden kaydedildi.

**Delikler, ve onlara etki eden hiçbir şey.** Topoloji "asallar boşluktur" cümlesine bir okuma daha sunuyor. Björner'in Δ_n kompleksinin yüzleri n'ye kadarki karesiz sayılar, köşeleri asallar; Euler karakteristiği Mertens fonksiyonu, ve kendisi bir küre demeti. k boyutlu deliklerini (n/2, n] aralığındaki, k + 1 asal çarpanlı tek karesiz b sayıları tam olarak sayıyor [Björner 2011, Teorem 3.1]. n büyürken her delik b'de doğuyor ve 2b'de ölüyor: u = log n ekseninde her biri tam log 2 yaşıyor (Şekil 15a; KS-40 deneyi, önceden kaydedilen kural yalnızca b = 1'in sınır çubuğunu kaçırdı). Bundan iki sonuç çıkıyor. Büyümeyle uyumlu her operatör doğum sırasında üçgen biçimli, köşegeninde her delik için serbest bir sayı var; yani bu yapı sıfırları özdeğer olarak zorlamıyor. Yapının dışına çıkan tek doğal eşleme, tek bir p asalıyla çarpmak, log p kadar bir kaydırma; yani yine 3. bölümün kaydırma operatörü. Bir eğri üzerinde aynı kompleks karesiz bölenlerden kuruluyor (Şekil 15b; KS-41). Delikleri Frobenius özdeğeri α'yı tam olarak nokta sayıları üzerinden taşıyor, ama Frobenius her kapalı noktayı sabit bıraktığı için onlara özdeşlik olarak etki ediyor. Delikler eksik boyutun ürettiğini sayıyor; o boyutun kendisi değiller.

![Şekil 15](../fig/explainer-holes-tr.png)

*Şekil 15.* (a) Björner kompleksinin kalıcılık çubukları, b ≤ 150 tek karesiz sayılar için, u = log n ekseninde, boyuta göre renkli; kesikli çizgiyi kesen çubuklar Δ₁₀₀'ün delikleri, ok 3 ile çarpma. (b) 𝔽₂ üzerinde iki eliptik eğrinin derece-D nokta sayısı eksi ℙ¹'inki (noktalar), −(1/D) Σ μ(D/e)·2Re(αᵉ) ile karşılaştırmalı (çizgiler): her D'de eşit. `paper/fig/sekil_anlatim_delikler.py` ile üretildi; KS-40 ve KS-41 deneyleri.

**Pozitifliğin yeri.** Son deneyler, 7. bölümdeki anlamda ikinci bir yönün neyi sağlaması gerektiğini soruyor. Önce üç gösterim soruyu daraltıyor. Tablonun iki işlemi x ↦ ax + b dönüşümlerini üretiyor. ℤ/P üzerinde, x ± 1, 2x, 3x adımları ve tersleriyle, bu yürüyüşün spektral aralığı 101 ile 5000 arasındaki 642 asal boyunca P^{−0,23} gibi düşüyor: grup toplamayı çarpmaya bağlıyor, ama genişletmiyor (KS-51 deneyi). x ↦ −1/x tersinmesini eklemek grubu SL₂'ye, doğruyu ℙ¹'e çeviriyor, ve aralık düşmeyi bırakıyor (üs −0,03; KS-52, bilinen bir karşıtlığın gösterimi; önceden kaydedilen eşikleri bir kolun yavaş yakınsaması yüzünden tutmadı). Tersinmeyi yinelemek sürekli kesirleri veriyor, ve Gauss dönüşümünün transfer operatörünün Fredholm determinantı modüler yüzeyin Selberg zeta fonksiyonunu veriyor [Mayer 1991; Lewis–Zagier 2001]. Bizim hesabımızda determinant Re s = ¼ doğrusunda, ζ'nin ilk iki sıfırı için t = γ/2'de sıfırlanıyor (KS-53); Re s = ½ doğrusunda ise t = 9,53'te, yüzeyin ilk cusp formunun beklendiği yerde (r₁ ≈ 9,5337, bellekten aktarılan bir değer; KS-54). Her tür sıfır kendi doğrusunda derin, ötekinde sığ. Yani tablodan j yerine 1/j konarak kurulan operatör, cusp formlarını öz-eşlenik, pozitif bir yapının koyduğu yerde tutuyor; ζ'nin sıfırları ise çeyrek birim solda, saçılma rezonansları olarak duruyor. ζ'nin sıfırları için eksik olan, o türden bir pozitiflik.

**Asal tarafından ölçülen pozitiflik.** Bu pozitifliğin ne olduğunu Weil ölçütü söylüyor [Weil 1952; Bombieri 2000]: Riemann hipotezi, tam olarak açık formülün karesel formu negatif olmadığında doğrudur. u = log x'te L uzunluğunda bir pencerede taşınan bir g sınama fonksiyonu için form üç tür terimin toplamı: kutup, arşimet yeri ve e^L'ye kadarki asal kuvvetleri; bütün γ'lar gerçelse Σ_γ \|ĝ(γ)\|²'ye eşit. Formu yalnızca asal tarafından kurduk, 10⁶'ya kadarki asallar ve 40'a kadarki frekanslarla, ve ilk 400 sıfırla karşılaştırdık (5·10⁻⁵ içinde uyum; KS-55 deneyi). Gerçek asallarla en küçük özdeğeri her L ≥ 2'de yuvarlama düzeyinde sıfır (Şekil 16a). Tek bir asalı silmek, pencere o asala ulaşır ulaşmaz onu negatif yapıyor: 2 için −0,57, 101 için −0,63, 10 007 için −0,09. Bir sıfırı doğrudan δ kadar kaydırmak onu yaklaşık δ²L³/6 kadar düşürüyor; dolayısıyla δ = 0,001, L = log 10⁶'da görünür. Yirmi Cramér rastgele asal kümesi L = 8'den itibaren −5 ya da daha aşağısını veriyor. Yukarıdaki kaba istatistiklerin tersine, bu ölçüm gerçek asalları rastgelelerinden hemen ayırıyor. Bu Weil'in teoremi, bir bulgu değil: gerçek asal kolu yalnızca aracı ayarlıyor, ölçülen şey üç büyüklük. Formu yerlere bölmek (KS-56) bir denge gösteriyor. Formun sıfırlandığı 158 yönde arşimet terimi yön başına +0,77 veriyor, asallar 0,83 götürüyor, kalanı kutup tamamlıyor (Şekil 16c). Bu istatistikte ∞ asallardan biri değil: kalan 19 yönde payı, en büyük tek asalın payının yaklaşık üç katı. Beş tahminden ikisi burada tutmadı: asallar bu yönlerin %59,5'ini taşıyor, tahmin %65–95'ti; kutup %24'ünü, tahmin %5'in altıydı (Şekil 16b).

![Şekil 16](../fig/explainer-weil-form-tr.png)

*Şekil 16.* (a) Asal tarafından kurulan Weil formunun en küçük özdeğeri, pencere uzunluğu L'ye karşı log ölçekte −λ_min olarak: gerçek asallar (\|λ_min\|, yuvarlama düzeyinde), tek bir asal silinmiş, bir sıfır doğrudan δ kadar kaydırılmış, ve yirmi Cramér modeli. Noktalı çizgiler log 101 ve log 10 007. (b) L = log 10⁶'da 10⁻⁶'nın üstündeki 19 özdeğerin toplamında asalların, kutbun ve ∞'un payları. (c) Öteki 158 yönde her terimin yön başına ortalaması. KS-55 ve KS-56 çıktılarından `paper/fig/sekil_anlatim_weil_formu.py` ile üretildi.

**Altı asaldan okunan sıfırlar.** En küçük özdeğer işaretinden fazlasını taşıyor. Connes, Consani ve Moscovici, kısa bir pencerede bu formun en küçük özdeğerinin özvektörünün Fourier dönüşümünün sıfırlarının, birkaç asalın Euler çarpanlarından, ζ'nin sıfırlarına yaklaştığını bildiriyor [Connes–Consani–Moscovici 2025]. Bunu kendi aracımızda yeniden ürettik (KS-57; beş tahminin beşi de tuttu). L = log 14 ile, yani yalnızca 13'e kadarki asallar girerken, ve 120 basamaklı aritmetikle, dönüşümün 60'ın altında tam 13 işaret değişimi var, ζ'nin oradaki 13 sıfırında: birincisi 4·10⁻⁴³, on üçüncüsü 10⁻¹³ içinde (Şekil 17). Kuruluşa hiçbir sıfır girmiyor. En küçük özdeğer 3,6·10⁻⁴⁷. 13 asalı silinince form artık pozitif değil ve hatalar 10⁻⁴ ile 10⁻² arasına çıkıyor. Çift duyarlık sıfırları 10⁻¹⁵'e kadar koruyor ve dört sahte sıfır ekliyor.

![Şekil 17](../fig/explainer-minimal-eigenvector-tr.png)

*Şekil 17.* (a) L = log 14'te Weil formunun en küçük özvektörü için log₁₀ \|ĝ(t)\|, kırmızıyla ζ'nin sıfırları; sıfırlar kullanılmadı. (b) ζ'nin 60'ın altındaki 13 sıfırının her birinden ĝ'nin en yakın sıfırına uzaklık: 120 basamak, çift duyarlık, ve 13 asalı silinmiş kontrol. `paper/fig/sekil_anlatim_minimal_ozvektor.py` ile üretildi; betik KS-57'nin özvektörünü yeniden hesaplıyor.

**Cusp'ı kapatmak.** Öteki yarı da aynı ölçüde ucuz. Eisenstein serisinin sabit terimi a₀(y, s) = ξ(2s)·y^s + ξ(2s − 1)·y^{1−s}, modüler yüzeyin cusp'ı y yüksekliğinde kapatıldığında sıfırlanan fonksiyon (bu bağı bellekten aktarıyoruz). Sıfırları her y ≥ 1 için Re s = ½ üzerinde, en çok iki gerçel sıfır dışında [Lagarias–Suzuki 2006; ilk sonucu Hejhal'e atfediyorlar]. y = 1, 2, 5 ve 1 < t < 50 için doğrudaki sayım dolanma sayısına eşit (29, 40 ve 54 sıfır), ve y büyüdükçe her sıfır aşağı kayıyor (KS-58 deneyi). Bunlar ζ'nin sıfırları değil. Ama y = 1'de γ/2'ye yakın duruyorlar: ortanca uzaklık bir aralığın 0,059'u, oysa ilişkisiz noktalar 0,25 verirdi; bu, tahminimizi çürüttü (Şekil 18a). Önceden kaydedilen ikinci bir bakış nedenini verdi (KS-59). y = 1'de doğrudaki fonksiyon Re ξ(1 + 2it), yani ξ'nin kritik doğrudan +½ ve −½ kaydırılmış değerlerinin ortalaması. Genel bir a kaydırmasıyla uzaklık a = ⅛'de 0,004'e düşüyor, a = ½'de ise yükseklikle artıyor, 10 000. sıfırın yakınında 0,157'ye (Şekil 18b, c). Koşudan sonra görüldü ki uzaklık a² gibi büyüyor; protokol orantılı varsaymıştı. Kesme, kendi sıfırlarını ζ'ninkilerin yakınına koyuyor, giderek daha uzağına.

![Şekil 18](../fig/explainer-shadow-tr.png)

*Şekil 18.* (a) 5 < t < 32 için Re s = ½ doğrusundaki sıfırlar: ζ'nin sıfırları için γ/2, ve y = 1, 2, 5 için a₀(y, s)'nin sıfırları. (b) ζ'nin sıfırlarından Re ξ(½ + a + iτ)'nun sıfırlarına ortanca uzaklık, aralık biriminde, a kaydırmasına karşı (ilk 29 sıfır). (c) Aynısı a = ½'de üç yükseklik aralığında; ilişkisiz noktalar 0,25 verir. KS-58 ve KS-59 çıktılarından `paper/fig/sekil_anlatim_golge.py` ile üretildi.

Yani iki yarı da var, ama ayrı ayrı. Sıfırlar, hiçbiri bulunmadan formdan okunabiliyor; öz-eşlenik bir kapatma da doğruya sıfır koyuyor. Var olmayan, ikisini birden yapan tek bir nesne: açık formülün formunun üzerinde bir nedenle pozitif olduğu bir yapı. Bu koşuların hiçbiri böyle bir yapının bir yüzey olduğunu göstermiyor. Form, doğru üzerinde duran her sıfır sistemi için pozitif; dolayısıyla onu ölçmek, geometrik bir kökeni çıplak olgudan ayıramaz. Bu itiraz koşulardan önce yazıldı. 7. bölümün diliyle, eksik boyut o nedene daraldı.

**Gölgeler, bir arada.** Bu bölümdeki deneylerin hiçbiri 7. bölümün aradığı nesneye dokunmuyor. Her biri ona dışarıdan ışık tutuyor ve bir izi kaydediyor. Bir durumda bu benzetme tam. Sıfırlar kritik doğrudaysa, ξ(½ + a + iτ)'nun fazının türevi Σ_γ a/(a² + (τ − γ)²) artı düzgün bir terim: a genişliğinde bir Poisson çekirdeğiyle bulanıklaştırılmış sıfırlar. Doğruya a uzaklığından bakmak, a genişliğinde bir bulanıklık demek; KS-59'un a² yasası bunun ilk terimi. Euler çarpımı yalnızca Re s > 1'de yakınsıyor, yani asallardan kurulan her araç en az ½ uzaklıktan bakıyor. Bundan iki şey çıkıyor, ve ikisi de ölçüldü. Bilgi kaybolmuyor ama üstel olarak küçülüyor: altı asal ilk sıfırı 43 basamakla veriyor, 3,6·10⁻⁴⁷'lik bir özdeğerin içinden (KS-57). Ve pozitiflik, gölgenin en az duyarlı olduğu yerde: doğrudan 10⁻³ kaydırılan bir sıfır formu 4·10⁻⁴ değiştiriyor (KS-55).

| Işığın tutulduğu yer | Gölge | Nesne hakkında sabitlediği |
|---|---|---|
| log ekseni (KS-28, KS-43) | ψ'nin spektrumunda sıfırlar | Bir akış taşıyor; sıfırlar onun frekansları, asallar logaritmalarıyla giriyor |
| Yerler (KS-38, KS-45–50) | ∞ küçük asalların arasında | Her asaldan ve ∞'dan aynı biçimde görünüyor |
| Formun payları (KS-56) | ∞ veriyor, asallar götürüyor, kutup dengeyi kapatıyor | Üç katmanı var: düzgün bir yoğunluk, asallar, ve kutbun iki terimi |
| Grup (KS-51, KS-52) | ax + b genişletmiyor; tersinmeyle genişletiyor | Simetrisi tablonun iki işleminden fazlası |
| Modüler yüzey (KS-53, KS-54) | ζ'nin sıfırları Re s = ¼'te rezonans | O yüzeyin içinde değil; yüzey onu açık ucundan görüyor |
| Kesik cusp (KS-58, KS-59) | ½ uzaklıktan bulanık bir gölge | Yüzeyi kapatmak onu yakalamıyor |
| Delikler (KS-40, KS-41) | Sayılıyor; onlara hiçbir şey etki etmiyor | Sayılacak bir şey yetmiyor; etki eden bir operatör gerekli |
| En küçük özvektör (KS-57) | 13'e kadarki asallardan 13 sıfır | Katı: birkaç asal ve ∞ alçak frekanslarını sabitliyor |

Birlikte okununca satırlar şunu tarif ediyor: asalların logaritmalarıyla göründüğü bir akış taşıyan; üç katmanlı, iki tek boyutlu ucu ve sıfırları taşıyan bir orta katmanı olan; ∞'u asallarla aynı düzeyde sayan; ve orta katmanında frekansları gerçel olmaya zorlayan bir iç çarpımı olan bir uzay. Bu tarif bizim değil. İz formülü açık formül olan bir akış, sıfırların içinde durduğu bir kohomoloji, ve Riemann hipotezini verecek bir pozitiflik, Deninger'in [Deninger 1998] ve Connes ile ortak yazarlarının [Connes 1998; Connes–Consani–Marcolli 2007] programlarının beyan edilmiş hedefleri; bunları özetlerinden biliyoruz. Deneylerin eklediği, her satırın yanında ölçülmüş bir sayı. Hangi parçanın ışık almadığını da gösteriyorlar: sekiz satırın yedisi akışa, katmanlara ve yerlere değiyor, hiçbiri iç çarpıma değmiyor. Bir fonksiyon cisminde o parça C × C üzerindeki kesişim sayılarından geliyor, ve burada ölçülen hiçbir şey bir kesişim sayısının yerini tutmuyor. Tablodaki her gölge, Euler çarpımı, fonksiyonel denklemi ve bir doğru üzerinde sıfırları olan her fonksiyon için de aynı olurdu; yani tablo nesnenin neye benzeyeceğini söylüyor, var olduğunu değil (tablo, kaynakları ve elenenler `audit/kiyas-2026-12-13-golgeler.md` dosyasında).

**Üç tür ışık.** Gölgelerin hepsi aynı türden değil. Görünür ışık bir siluet verir, X-ışını içeriden geçen izdüşümler verir, manyetik rezonans da bir cismin çınladığı frekansları verir; satırlar aynı biçimde ayrılıyor. Formun işareti (KS-55), payları (KS-56) ve asalların ve sıfırların sayımları siluet: sıfırları doğruda duran her sistem için aynı çıkıyorlar, nesnenin nerede durduğunu söylüyorlar, neden yapıldığını değil. En küçük özvektör (KS-57) X-ışınına daha yakın. Açık formül bir sınama fonksiyonunu içeriden geçirip sıfırlar üzerinden bir toplam döndürüyor; her sınama fonksiyonu bir bakış yönü, ve KS-57 hiçbirini kullanmadan on üç sıfırı tek tek geri veriyor. Yönler sınırlı, çünkü asallar en az ½ uzaklıktan bakıyor; bedeli o koşunun gerektirdiği 120 basamak ve çift duyarlıklı kolundaki dört sahte sıfır. Log ekseni (KS-28, KS-43) ve modüler yüzey (KS-53, KS-54) rezonans ölçümleri, ve burada okuma neredeyse harfi harfine: log x'te bir sinyal olarak alınan ψ(x) − x'in spektrum tepeleri sıfırlarda, ve cusp'a gönderilen bir dalga ζ'nin sıfırlarını Re s = ¼'te rezonans olarak geri getiriyor. Benzetme iki yerde kırılıyor. Görüntüleme neyin nerede olduğunu gösteren bir resimle biter, ve o resim ilke olarak zaten eksiksiz, çünkü açık formül hiçbir şey kaybetmiyor; eksik olan daha keskin bir görüntü değil, pozitifliği zorunlu kılan yapı, yani yukarıdaki ışık almayan parça. Ve gerçek görüntülemede ışın cisimden ayrı vardır; asallar ve sıfırlar ise aynı şeyin iki yazımı. Bu ayrım bir okuma, bir sonuç değil; tablonun satırları bağımsız bakış yönleri değil, ve onlardan nesnenin yeniden kurulduğu iddia edilmiyor.

**Çarpım kaldırılınca.** Gölgelerin son kaydı tersinden sınanabiliyor: fonksiyonel denklem kalsın, Euler çarpımı gitsin. Tablo asalı bölünebilirlikle değil boşlukla tanımlıyor, ve boşluk olmak indirgenemez olmak demek (2. bölüm). ℤ'de ikisi aynı şey; ℤ[√−5]'te değil: 6 = 2·3 = (1 + √−5)(1 − √−5). O halkanın elemanlarını normlarına göre sayan seri F(s) = Σ′ (x² + 5y²)^{−s}, bir Epstein zeta fonksiyonu. ζ ile aynı türden bir fonksiyonel denklemi var, Euler çarpımı yok. İki parçaya ayrılıyor, F = A + B: A = ζ(s)·L(s, χ₋₂₀) halkanın ideallerini sayıyor, B = L(s, χ₋₄)·L(s, χ₅) ikinci sınıfın payı. İkisinin de Euler çarpımı var, toplamlarının yok (ayrışımı bellekten yazdık; koşunun ilk kapısı onu kafes toplamına karşı 5·10⁻¹² içinde doğruladı). 1 ≤ Im s ≤ 200 penceresinde A'nın 253, B'nin 251 sıfırının hepsi kritik doğruda; F'nin 253 sıfırından 70'i, 35 çift olarak, doğrunun dışında (KS-60; Şekil 19). İlki 0,933 + 15,668i'de. Bu bilinen bir sonucun yeniden üretimi: bu form için doğrunun dışında bir sıfır Potter ve Titchmarsh'a, sınıf sayısı 1'den büyük formlar için Re s > 1'de sonsuz çok sıfır Davenport ve Heilbronn'a atfediliyor [Potter–Titchmarsh 1935; Davenport–Heilbronn 1936; ikisini de atıf yapan makalelerden biliyoruz]. Dört tahminden biri çürüdü: sıfırların en az %80'inin doğruda kalacağını yazmıştık, %72,3'ü kaldı. Pencerede Re s > 1 olan sıfır yok; en büyük gerçel kısım 0,955. Aynı halkayı ideallerle saymak sıfırları doğruda tutuyor, elemanlarla saymak tutmuyor. Yani gölgelerin tarif ettiği nesne için fonksiyonel denklem ve doğru yoğunluk yetmiyor; bu fonksiyonda kaldırılan tek şey çarpımdı.

![Şekil 19](../fig/explainer-euler-product-tr.png)

*Şekil 19.* (a) F(s) = Σ′ (x² + 5y²)^{−s} serisinin 1 ≤ Im s ≤ 200 penceresindeki sıfırları: doğrudaki 183 sıfır (çizgiler) ve dışındaki 35 çift (noktalar; her çift Re s = ½'ye göre simetrik). (b) Onluk dilimlerde doğrudaki ve dışındaki sıfır sayıları. (c) A = ζ·L(χ₋₂₀), B = L(χ₋₄)·L(χ₅) ve F = A + B için doğrudaki sıfırların payı. KS-60 çıktılarından `paper/fig/sekil_anlatim_euler_carpimi.py` ile üretildi.

**Aritmetik değerden geçmek.** Tam sayılar gerçel sayıların içinde duruyor; seri de gerçel bir parametreyle yazılıp aritmetik değerden geçirilebilir. İki aile denedik. İlkinde ızgaranın biçimi değişiyor: F_c(s) = Σ′ (x² + c·y²)^{−s}, her gerçel c > 0 için fonksiyonel denklemini koruyor. Im s ≤ 40 penceresinde, denenen on yedi c değerinden yalnızca 1, 2, 3, 4 ve 7'de bütün sıfırlar doğruda; öteki on ikisinde 4 ile 12 arasında sıfır dışarıda (KS-61; Şekil 20a). Bu beş değer, x² + c·y² formunun sınıfında tek olduğu değerler (bellekten aktarılan klasik bir liste); orada seri, bir ölçek ve 2 asalındaki sonlu bir çarpan dışında, bir Euler çarpımı. Ayrım tek türlü çarpanlara ayrılma değil: ℤ[√−3] ve ℤ[√−7] tek türlü ayrılmıyor, sıfırları yine doğruda. İki tahmin çürüdü. Küçük tam sayıların arasında (c = 1,5; 2,5; 3,5) sıfırların doğruda kalacağını yazmıştık; 6, 10 ve 6 sıfır ayrılıyor. c = 5'in üç çifti c boyunca izlendiğinde her biri sonlu bir aralıkta doğrunun dışında (yaklaşık 4,00–6,3, 4,45–5,15 ve 4,97–5,45) ve iki uçta doğruya dönüyor (Şekil 20b). İlk çiftin 4 ile 5 arasında, kesin içeride döneceğini yazmıştık; 4,00 ile 4,02 arasında dönüyor, ve koşu bunu 4'ten ayırmıyor. Yani 5, kendi sıfırları için özel bir nokta değil; özel olanlar, sıfırların hepsinin döndüğü değerler. Şekil çizilirken kayıtlı yollarda görüldü ki ikinci çift 4,60 ≤ c ≤ 4,94 arasında Re s > 1'e çıkıyor (en çok 1,083); bu önceden kaydedilmedi.

İkinci ailede dizinin başlangıcı kayıyor: ζ(s, a) = Σ_{n ≥ 0} (n + a)^{−s}, Hurwitz zeta fonksiyonu. a = 1 ζ'nin kendisi; a = ½ tek sayılar, (2^s − 1)·ζ(s). Öteki değerlerde seri bir çarpım tablosundan gelmiyor: n + a sayıları çarpma altında, ölçek dışında, kapalı değil. On dört a değerinde ve Im s ≤ 60'ta (KS-62), ½ ve 1 dışında hiçbir değerde doğruda sıfır yok (Şekil 20c). a = 0,999'da ilk sıfırın gerçel kısmı doğrudan 0,00098365 uzakta; ∂ζ(s, a)/∂a = −s·ζ(s + 1, a) eşitliğinden çıkan birinci mertebe kayma, (a − 1)·ρ·ζ(ρ + 1)/ζ′(ρ), 0,00098358 veriyor. On kat uzakta, a = 0,99'da, kayma 10,006 kat. Sıfırların doğrudan ortalama uzaklığı a = 0,9, 0,95, 0,99, 0,999 boyunca 0,285, 0,181, 0,036, 0,0036. Dört tahminin dördü de tuttu. Sıfırlar 1'e doğrusal bir hızla varıyor; doğru, a = 1'de bulundukları yer, yaklaşırken yöneldikleri bir yer değil. Davenport ve Heilbronn'un bu aile için bilinen sonucu da görünüyor: a = 0,8 ve 0,9'da gerçel kısmı 1,11 ve 1,09 olan sıfırlar var (koşudan sonra görüldü).

İki ailede de bütün sıfırların doğruda olduğu parametre değerleri, serinin Euler çarpımı olduğu değerler, ve ikisinde de bu değerler yalıtılmış: gerçel parametre aritmetik değere düzgün yaklaşıyor, sıfırlar doğruya ancak o değerde oturuyor. Pencereler sonlu (yükseklik 40 ve 60).

![Şekil 20](../fig/explainer-arithmetic-value-tr.png)

*Şekil 20.* (a) F_c(s) = Σ′ (x² + c·y²)^{−s} için 1 ≤ Im s ≤ 40 penceresinde doğrunun dışındaki sıfır sayısı, on yedi c değerinde; yeşil: hiç yok. (b) c = 5'in doğru dışındaki üç çiftinin gerçel kısımları, c boyunca izlenmiş; her halka bir çift, kesikli çizgi c = 4. (c) Hurwitz zeta fonksiyonunun sıfırları, a = 1, 0,99, 0,9 ve 0,8 için. KS-61 ve KS-62 çıktılarından `paper/fig/sekil_anlatim_euler_carpimi.py` ile üretildi.

**Sessiz değerlerin genişliği.** Beş değerin iki yanına 0,001 ile 0,1 arasında beş uzaklıkta baktık (KS-63; Şekil 21a). Beklenti şuydu: doğrudaki basit bir sıfır tek başına ayrılamaz, sıfırlar çift sıfırdan geçerek çiftler hâlinde ayrılır; dolayısıyla sonlu bir pencerede sessiz küme bir aralık olmalı, ve genişliğini o değerde doğru üzerindeki en yakın çift belirlemeli. Dokuz yanın yedisinde öyle: 1'in üstünde, 2'nin üstünde ve 7'nin iki yanında yarı genişlik en az 0,01; 2'nin ve 4'ün altında 0,003 ile 0,01 arasında; 3'ün altında 0,001 ile 0,003 arasında. 3'ün ve 4'ün üstünde ise aralık bulunmadı: c = 3,001'de iki çift, c = 4,001'de bir çift doğrunun dışında. Beş tahminden ikisi çürüdü. Biri bu; öteki, 2'nin altında bir çiftin 0,01'de ayrılmış olması, oysa c = 2'de doğrudaki en yakın iki sıfırın arası 0,35. Yani genişliği yalnızca aradaki boşluk değil, sıfırların c ile ne kadar hızlı yürüdüğü de belirliyor. Koşudan sonra, iki noktadan yapılan bir uzatma çiftlerin 4,0007 ve 3,0001 dolayında ayrıldığını gösteriyor; koşu çok kısa bir aralığı tam 3'te ayrılan bir çiftten ayırmıyor. Sonradan yaptığımız kaynak taraması bu resmin büyük kısmının bilindiğini gösterdi. McPhedran aynı toplamda sıfırların doğrudan çiftler hâlinde, türevin sıfırlandığı bir noktadan geçerek ayrıldığını gösteriyor ve 4'ün üstündeki geçişi on basamakla veriyor: 4,0007109410 ile 4,0007109411 arası, yükseklik 16,34 ile 16,38 arasında [McPhedran 2016]; bizim uzatmamız (4,0007, yükseklik 16,36) bununla uyuşuyor. Bétermin, Šamaj ve Travěnec aynı aileyi 21 yüksekliğine kadar tarıyor, doğrudaki iki sıfırın birleştiği "kenar" noktalarını tanımlıyor, yanlarında karekök yasasını veriyor ve 1, 2, 3, 4, 7 değerlerinden hiçbir doğru dışı sıfır eğrisinin geçmediğini bildiriyor [Bétermin–Šamaj–Travěnec 2021]. Okuduğumuz kadarıyla ikisi de bu beş değerin iki yanındaki sessiz aralıkların genişliklerini vermiyor; bize ait olabilecek kısım dokuz yanın tablosu. Bu iki kaynağı bir aracın çıkardığı HTML metninden biliyoruz; ikincisinin yaklaşık üçte ikisi yalnızca özet olarak okundu.

**Merdiven, üç pencerede.** En küçük özvektörün okuması bir pencerede yapılmıştı (L = log 14). İki pencere daha koştuk, tahminleri ilkinden çıkararak (KS-64; Şekil 21b, c). L = log 6'da forma yalnızca 2, 3 ve 5 giriyor; L = log 30'da 29'a kadarki asallar. Üç pencerede de 0,5'in üstünde tam 14 özdeğer var, kalanı küçük: bant 13 sıfır taşıyor, ve küçük yönlerin sayısı boyut eksi 14. En küçük özdeğer 2·10⁻²² ve 2·10⁻⁷⁰; ilk pencereden taşınan kestirim 10⁻¹⁸ ve 10⁻⁷¹ idi. İlk sıfırın hatası 7·10⁻¹⁹ ve 6·10⁻⁶⁶. Hata sıfırdan sıfıra, pencere büyüdükçe dikleşen bir merdivenle artıyor: sıfır başına 1,37, 2,33 ve 3,20 basamak. Altı tahminden ikisi kısa pencerede çürüdü: merdiven orada tam geometrik değil (R² = 0,965; eşik 0,97 idi), ve üç asalla on üç sıfırın son ikisi 3·10⁻³ ve 4·10⁻² uzakta kalıyor. Bu ölçümlerin ikisi bilinen sonuçların örneği. Dönüşümün bantta tam 13 işaret değişimi olması, en küçük özvektörün dönüşümünün bütün sıfırlarının gerçel olduğunu söyleyen bir teoremin örneği [Connes–van Suijlekom 2025]. En küçük değerin pencereyle düşüşü de çalışılmış: Zhu, bant sınırı koymadan, penceredeki en küçük değer için sertifikalı alt ve üst sınırlar ve prolate kuramının Landau–Widom sabitini taşıyan deneysel bir yasa veriyor [Zhu 2026]. Onun L'si bizimkinin yarısı. Tablosuyla karşılaştırınca (koşudan sonra): L = log 6'da bizim 2,0·10⁻²² değerimiz, onun aynı penceredeki 5,9·10⁻²³ üst sınırının yaklaşık iki katı içinde. L = log 14 ve log 30'da bizim değerlerimiz onunkilerin çok üstünde (10⁻⁴⁷'ye karşı 10⁻⁶⁴ dolayı; 10⁻⁷⁰'e karşı 10⁻¹⁵³ dolayı, tablosundan ara değer alarak). Nedeni bandımız: Zhu pencerenin çözme sınırını T* = 2πe^{2L} olarak veriyor, bu üç pencerede 38, 88 ve 188; bizim bandımız 60'ta duruyor, yani yalnızca ilk pencereyi kapsıyor. Bu okumayı önkayıtla sınadık (KS-65): L = log 14'te bandı 60'tan 150'ye açınca en küçük değer 10⁻⁴⁷'den 4,5·10⁻⁶⁴'e iniyor, tablodan beklenen yere; büyük özdeğerlerin sayısı da 14'ten 51'e çıkıyor. Dört tahminin ikisi çürüdü: değer 150'de henüz yakınsamamış (son adımda 2,7 basamak daha düştü), dolayısıyla bu pencerede sayı sayı karşılaştırma yapılamıyor; ve "banttaki sıfır sayısı artı bir" kuralı tutmuyor. Bandı 250'ye açan ikinci bir koşuda (KS-66) değer oturuyor: 200'den 250'ye yalnızca onda bir basamak değişiyor ve 1,6·10⁻⁶⁴ oluyor, tablodan ara değerle alınan 2,9·10⁻⁶⁴'ün yaklaşık yarısı. Burada da iki tahminimiz çürüdü: üç adımdan yaptığımız uzatma iki basamak daha düşüş öngörmüştü, düşüş ise durdu. Büyük olmayan özdeğerlerin sayısı bant 120'den 250'ye hep 14. Demek ki "14 büyük özdeğer" ve "yön başına 3,5 basamak" pencerenin değil, 60'taki bant sınırının özellikleri. Zhu ayrıca çift duyarlığın bu hesapta sahte negatif özdeğerler ürettiğini belgeliyor; KS-57'nin çift duyarlıklı kolundaki dört sahte sıfır aynı tuzak. Bu kaynakların özetlerini ve girişlerini, Zhu'nun ayrıca 3. tablosunu okuduk; kanıtlarını okumadık.

![Şekil 21](../fig/explainer-quiet-ladder-tr.png)

*Şekil 21.* (a) c = 1, 2, 3, 4, 7 değerlerinin iki yanında, beş uzaklıkta, 1 ≤ Im s ≤ 40 penceresinde doğrunun dışındaki sıfır sayısı; yeşil: hiç yok. (b) ζ'nin 60'ın altındaki 13 sıfırının her birinde okuma hatası, üç pencerede; kesikli çizgi 10⁻³. (c) Aynı üç pencerede formun özdeğerleri; yeşil şerit 0,5'in üstündeki 14 özdeğer. KS-57, KS-63 ve KS-64 çıktılarından `paper/fig/sekil_anlatim_sartname.py` ile üretildi.

**Sondan başa.** Aranan yapı bilinmiyor; ama var olsaydı neleri sağlaması gerektiği yazılabilir, ve liste adayları elemek için kullanılabilir. Bu hamle yeni değil: Weil'in ölçütü, Grothendieck'in standart sanıları ve yukarıda anılan programlar böyle kurulu. Pozitifliğin bir *nedeni*, formu bir uzunluğun karesi olarak yazmak demek: sınama fonksiyonlarından uzunluğu olan bir uzaya giden bir T dönüşümü ve form(g) = ‖T g‖². Bir eğri için neden C × C üzerindeki kesişim sayıları. Tek bir yer için de biliniyor: asalların girmediği kısa pencerede form koşulsuz pozitif [Yoshida 1992], ve arşimet yeri için, yazarlarının deyişiyle olası bir kavramsal neden, Sonin uzayı üzerindeki ölçekleme etkisi [Connes–Consani 2020]; sonlu sayıda yere genişletilmesi [Connes–Consani–Moscovici 2023]'te. Bütün yerler için açık. Deneylerden çıkan liste şu:

| | Aday şunu yapmalı | Nereden |
|---|---|---|
| S1 | açık formülü vermeli: asallar log p ile, kutbun iki terimi, arşimet terimi | teorem |
| S2 | formu, sıfırları kullanmayan bir nedenle, bir uzunluğun karesi olarak vermeli | Weil ölçütü |
| S3 | Euler çarpımını kullanmalı; fonksiyonel denklem ve doğru yoğunluk yetmiyor | KS-60, KS-61, KS-62 |
| S4 | tek bir asal çıkarılınca bozulmalı | KS-55 |
| S5 | ∞'u asallarla aynı düzeyde saymalı | KS-45–50, KS-56 |
| S6 | bir operatör taşımalı, yalnızca bir sayım değil | KS-40, KS-41 |
| S7 | bir yükseklikte kapatılmış modüler yüzey olmamalı | KS-53, KS-54, KS-58, KS-59 |
| S8 | bant sınırlı bir pencerede burada ölçülen sayımı vermeli (aletin ayarı; yapının bir özelliği değil) | KS-57, KS-64 |
| S9 | bir eğri için C × C üzerindeki kesişim formuna inmeli | teorem (bellekten) |

Bu çalışmada kurulan her aday bir maddede düşüyor (Şekil 22). Listenin sınırı da yazılmalı: S2 dışındaki her madde, sıfırların doğruda olmasından ve bilinen teoremlerden çıkıyor. Bir aday öteki sekizini geçse S2 hakkında bir şey göstermiş olmaz; liste neyin aranan yapı *olamayacağını* söylüyor, yapının var olduğunu değil. Zhu ayrıca pozitiflik yolunun tek başına Riemann hipotezine ulaşamayacağını öne sürüyor, gereken frekans eşiği çift üstel büyüdüğü için [Zhu 2026]; bu savı değerlendirecek durumda değiliz. Liste, kaynakları ve sınanmamış adaylar `audit/kiyas-2026-12-13-sartname.md` dosyasında.

![Şekil 22](../fig/explainer-specification-tr.png)

*Şekil 22.* Şartnamenin dokuz maddesi ve altı aday. Kırmızı: adayın düştüğü madde. Koyu kırmızı: rastgele asallarla form negatif ölçüldü. Taralı: bu çalışmanın aletleriyle sınanamayan iki madde. `paper/fig/sekil_anlatim_sartname.py` ile üretildi.

**Sonraki koşular merdivende (2026-12-16'da eklendi).** Bu bölüm yazıldıktan sonra yapılan dört koşu (KS-93 – KS-96) ve onlara eşlik eden okuma, 8. bölümdeki merdivene yerleştirilebiliyor. Hiçbiri merdiveni tırmanmıyor.

| Basamak | Oraya düşen | Ne ekledi |
|---|---|---|
| Çarpım | Herhangi bir dizinin tablosundaki boşluklar (KS-94); toleransla okunan reel üreteçli sistemler (KS-95); kanıtlanabilen önermeler (KS-96) | Basamağın yanında bir eksen: bir elemanın boşluk olup olmadığı değil, hükmün ne kadar bozulmaya dayandığı. Tanım tam sayıları hiç kullanmıyor; tam sayılarda olan şey katı aralık |
| Faz | yok | |
| Sıfır istatistiği, sıfır kümesi | Beurling sistemleri üzerine okuma | Sıfırların yeri çarpımsal yapıdan çıkmıyor: Riemann hipotezinin karşılığı reel üreteçli bazı sistemlerde tutuyor, bazılarında tutmuyor [Broucke–Debruyne–Révész 2023, giriş; Diamond, Montgomery ve Vorhauer ile Zhang'ı aktararak] |
| Operatör | KS-93; Connes ve Consani okuması | Weil formu bu basamağın aleti. 9. bölümde onunla ölçülenlerin çoğu yayımlanmış sonuçları yeniden üretiyor (`audit/prior-art-2026-12-16.md`, C ve D bölümleri). "Çarpma operatörü bilinmiyor" satırı yerinde duruyor |
| Aile, Langlands | yok | |

*Yine iki lif.* Boşluk tanımı tümüyle çarpma lifinde yaşıyor: 1, 5, 9, … dizisinde bileşik olan 9 bir boşluk ve asallar gibi davranıyor (KS-94). Tam sayıları ayıran şey toplama tarafında. Bir reel sistemin üreteçlerinin kesin okunup okunamayacağı elemanları arasındaki farklara bağlı (KS-95); tam sayılardan başka bir sistemin bu farkları hem alttan hem üstten sınırlı tutup tutamayacağı ise Lagarias'ın açık bir sorusu, Ruzsa'nın da bir sanısı var [Ruzsa 2023]. Bu soru, çarpma ile toplamanın aynı kümede katı olup olamayacağını soruyor.

*İçinde ½ olan bir eşitsizlik.* Reel üreteçli bir sistemde α, asallarının sayımındaki en iyi üs olsun, ψ(x) = x + O(x^(α+ε)); β da tam sayılarının sayımındaki, N(x) = ax + O(x^(β+ε)). Hilberdink her sistem için max(α, β) ≥ ½ olduğunu gösterdi; γ Möbius toplamının üssü olmak üzere α, β, γ'nın en büyük ikisi eşit ve en az ½ [Neamah–Hilberdink 2019; Broucke–Debruyne–Révész 2023, ilkine bir tür belirsizlik ilkesi diyor]. Tam sayılarda β = 0 ve Riemann hipotezi α = ½ demek: tam sayılar olabilecek en düzenli biçimde sayılıyor, asalları da eşitsizliğin o durumda izin verdiği kadar düzenli. Bunu, 7. bölümün anlattığı iki lif arasındaki gerilimin sayım biçimi olarak okuyoruz. Bu okuma bizim; makaleler bunu söylemiyor ve yalnızca girişlerini okuduk.

*Aynı olmayan iki özellik.* 2 asalını bir reel sayıyla değiştirmek ζ(s)'yi, sıfırları ve kutupları Re s = 0 üzerinde olan bir çarpanla çarpıyor; şeritteki sıfırlar yerinde kalıyor. Aynı değişiklik toleransla kesin okumayı bozuyor (KS-95: aralarında 5·10⁻⁷ olan elemanlar, asalların %0,9'u yanlış okunuyor). Yani en küçük farklara bağlı olan kesin okunabilirlik, sayımlara bağlı olan sıfırların yerine bağlı değil. Hesap iki satır, bizim, ve kimse denetlemedi.

*KS-31 ile karşılaştırma.* KS-31 de Beurling sistemlerinden tablolar kurmuştu; iki koşu örtüşmüyor. Orada sözde asallar rastgele tam sayılardı (her m, 1/log m olasılıkla alındı), çarpımlar sayıca eşit olsalar bile ayrı eleman sayıldı ve soru, simetrikleştirilmiş kesitin bir spektral istatistiğinin gerçek asalları sahtelerinden ayırıp ayıramayacağıydı; ayıramadı (yirmi tabloda 0,409 – 0,518'e karşı 0,503). KS-31, ℤ'nin asallarını bu sınıfın içinde seçmenin "daha ince bir alet" gerektirdiği sonucuna varmıştı. KS-95 reel üreteçler aldı, sayıca eşit çarpımları bir tablonun yaptığı gibi tek eleman saydı ve tablonun üreteçleri çarpımlardan ayırıp ayıramayacağını sordu. Elemanların aralığı, bu ikinci soru için, öyle bir ince alet; birinci soruyla ilgisi olduğunu buradaki hiçbir şey göstermiyor. Bu karşılaştırma iki koşudan da sonra yapıldı.

**Harita, tamamlanmış hâliyle.** 8. ve 9. bölümler 7. bölümdeki haritaya son iki satırı ekliyor. Son koordinatta zor problemlerin neden zor olduğu bir resme dönüştü: çarpma bir ızgara, toplama tek bir eğri, ve ikisi yalnızca sonlu kez buluşuyor. Haritanın tamamı bu; açık problemler, haritada yolun olmadığı yerler.

## Yöntem üzerine bir not (taslak)

Bu yazının arkasındaki hesaplar önkayda alındı: tahminler, eşikler ve çürütme koşulları her koşudan önce yazıldı, çürüyen hipotezler saklandı. Protokoller, kod ve sonuçlar, hash'lerle birbirine bağlı olarak eşlik eden depoda duruyor. Türetmeler, kod ve denetim bir yapay zekâ modelinin (Claude, Anthropic) desteğiyle yapıldı; sorular, yön ve her ifadenin sorumluluğu yazara aittir. Literatür taraması, çalışma sırasında yapılan iki yenilik iddiasını düzeltti: 6. bölümdeki toplamsallık kusuru Pasten'in sorusunun sabit türevli, saf bir hali çıktı, ve Pasten türevleri Laniewski ve Müller tarafından zaten hesaplanmıştı. İki düzeltme de depoda saklanıyor.

**9. bölümün arkasındaki deneyler.**
- 1_{a+b asal} Hankel matrisinin aralıkları Poisson benzeri, Cramér modelleri gibi (KS-27).
- Λ'nın simetrikleştirilmiş Dirichlet kesiti önce kontrolünden saptı (z = 2,6, KS-29). Eşlenmiş kontroller tekrarlanan ağırlıkların bir karıştırıcı olduğunu gösterdi; 2σ'nın altında, eşiği tanımlanmamış z = 1,8'lik bir artık kalıyor (KS-30).
- Rastgele Beurling asallarından kurulan tablolar gerçeğinden ayırt edilemiyor (KS-31). İkinci, eşlenmiş bir şema geçidini iki kez geçemedi ve hüküm vermedi (KS-32).
- Yalnızca büyük asalları oynatmak taban oranını sınırda çürüttü (z = 2,92); küçük kesimli koşu geçidini geçemedi. Çakışan özdeğerlerin bu oynatmada ayrıştığı, koşudan sonra yapılmış bir okuma (KS-33).
- 91 806 asal çiftinin q_p(ℓ) ve q_ℓ(p) Fermat bölümleri birbirinden bağımsız (KS-34). 2'nin ve 3'ün 10⁷'ye kadarki 664 576 asal boyunca Fermat bölümleri bağımsız, düzgün dağılmış rastgele yürüyüşler gibi davranıyor (KS-35).
- İlk k asalın çarpımlarından oluşan, ortak çarpanı olmayan x + y = z toplamlarının sayısı k = 2, …, 6 için 4, 17, 63, 190 ve 545; sınır 10¹⁰'dan 10¹¹'e çıkınca değişmiyor. Önceden kaydedilen eğim sınırı tuttu, doğrusal model çürüdü: büyüme yavaşlayarak artıyor (KS-36).
- Moitra'nın ayrım sınırı, 3. bölümün matris kaleminin hangi sıfır çiftlerini ayırdığını sıralıyor ama keskin bir eşik değil; KS-28'deki γ₄ hatası pencere ya da model derecesi ne olursa olsun 0,02 civarında kalıyor (KS-39, iki tohum da çürüdü).
- Björner kompleksi: her kalıcılık çubuğu [b, 2b); önceden kaydedilen kural yalnızca b = 1'in çubuğunu kaçırdı (KS-40). 𝔽₂[t] ve iki eliptik eğri üzerinde aynı kompleks shifted, ve Betti sayıları α'yı nokta sayıları üzerinden taşıyor (KS-41).
- Kalemin sıfır alt uzayı 10⁵'ten 10⁸'e sabit kalıyor; Cramér'in rastgele asallarınınki dört ila altı kat daha fazla kayıyor (KS-43; rank temelli ilk araç sonuç vermedi, KS-42). S-birim çözümlerinin yerlere yakınlıkları ℤ'de birbirinin yerine geçmiyor (KS-44); yeni veride ∞ küçük asalların arasına düşüyor (KS-45). 2'nin tek asalların çizgisinden ayrılır görünmesi, rastgele üçlü tabanının eğriliğiyle açıklanıyor (KS-46); böyle bir taban her yerden çıkarılınca ∞ küçük asalların arasında kalıyor, konumu tabana bağlı (KS-47, KS-48); rastgele üçlülerde ∞ dahil her yer tek bir üstel yasaya uyuyor (KS-49).
- S-birim çözümlerinde ortak üstel kuyruğun eğimi, 6 ila 8 asalla, ∞ dahil her yerde −½'ye yakın; değer asal eklendikçe kayıyor ve bir sabit olarak öne sürülmüyor (KS-50).
- ℤ/P üzerinde x ↦ ax + b yürüyüşünün spektral aralığı P^{−0,23} gibi düşüyor; bir regresyon ölçütü kendi tasarımı yüzünden çürüdü (KS-51). Tersinme eklenince aralık düzleşiyor; eşikler bir kolun yavaş yakınsaması yüzünden tutmadı (KS-52).
- Gauss dönüşümünün transfer operatörü Wirsing sabitini 3·10⁻¹² içinde, determinant minimumlarını Re s = ¼ üzerinde 7,06 ve 10,52'de veriyor (KS-53). Re s = ½ üzerinde 9,53'teki cusp formu sıfırı tuttu; "Riemann konumlarında çukur yok" koşulu 7,05'teki sığ bir gölge yüzünden çürüdü (KS-54).
- Asal tarafından Weil formu: geçit ve dokuz tahminin hepsi tuttu (KS-55). Yerlere göre payları: üç tahmin tuttu, ikisi çürüdü (KS-56).
- En küçük özvektör, bir yeniden üretim: beşte beş tuttu (KS-57). Kesik cusp: üçü tuttu, "γ/2 ile ilişkisiz" tahmini y = 1'de çürüdü (KS-58). İkinci bakış üç ölçütte de tuttu; kestirimi orantılı bir yasa varsaymıştı, veri karesel olanı gösteriyor (KS-59).
- x² + 5y² serisi, bir yeniden üretim: 253 sıfırın 70'i doğrunun dışında; dört tahminden üçü tuttu, "en az %80'i doğruda" çürüdü (KS-60; betiğin bir karar satırı hatalıydı, ayrı bir commit'le düzeltildi). x² + c·y², on yedi c: yalnızca 1, 2, 3, 4, 7'de hepsi doğruda; beş tahminden ikisi çürüdü (KS-61). Hurwitz zeta, on dört a: dört tahminin dördü tuttu (KS-62).
- Sessiz değerlerin çevresi: dokuz yanın yedisinde aralık; 3'ün ve 4'ün üstünde bulunmadı; beş tahminden ikisi çürüdü (KS-63). Merdiven iki yeni pencerede: sayım ve büyüklük tuttu; altı tahminden ikisi log 6'da çürüdü (KS-64). KS-57'nin sonuç dosyasındaki bir sayım cümlesi yanlıştı ("on dört küçük özdeğer"; kayıtlı listede on üç); KS-64 protokolünde düzeltildi.

## Kaynaklar

*Alfabetik; 2026-12-12'de web kaynaklarıyla doğrulandı. İngilizce metindeki listeyle aynı.*

- V. Ramaswami Aiyar, Sundaram's sieve for prime numbers, *The Mathematics Student* 2 (1934), no. 2, 73.
- E. J. Barbeau, Remarks on an arithmetic derivative, *Canad. Math. Bull.* 4 (1961), 117–122.
- M. V. Berry and J. P. Keating, The Riemann zeros and eigenvalue asymptotics, *SIAM Rev.* 41 (1999), 236–266.
- E. B. Bogomolny and J. P. Keating, Gutzwiller's trace formula and spectral statistics: beyond the diagonal approximation, *Phys. Rev. Lett.* 77 (1996), 1472–1475.
- L. Bétermin, L. Šamaj and I. Travěnec, Interplay between critical and off-critical zeros of two-dimensional Epstein zeta functions, arXiv:2110.09368 (2021).
- E. Bombieri, Remarks on Weil's quadratic functional in the theory of prime numbers, I, *Atti Accad. Naz. Lincei Rend. Lincei Mat. Appl.* 11 (2000), 183–233.
- F. Broucke, G. Debruyne and Sz. Gy. Révész, Some examples of well-behaved Beurling number systems, arXiv:2309.01567 (2023); introduction read.
- A. Buium, *Arithmetic Differential Equations*, Mathematical Surveys and Monographs 118, American Mathematical Society, 2005.
- A. Björner, A cell complex in number theory, *Adv. in Appl. Math.* (online 2010), doi:10.1016/j.aam.2010.09.007; arXiv:1101.5704.
- P. L. Chebyshev, Mémoire sur les nombres premiers, *J. Math. Pures Appl.* (1) 17 (1852), 366–390.
- J.-R. Chen, On the representation of a larger even integer as the sum of a prime and the product of at most two primes, *Sci. Sinica* 16 (1973), 157–176.
- A. Connes, Trace formula in noncommutative geometry and the zeros of the Riemann zeta function, arXiv:math/9811068 (1998).
- A. Connes and C. Consani, Geometry of the arithmetic site, *Adv. Math.* 291 (2016), 274–329.
- A. Connes and C. Consani, Weil positivity and trace formula, the archimedean place, arXiv:2006.13771 (2020).
- A. Connes, C. Consani and M. Marcolli, The Weil proof and the geometry of the adèles class space, arXiv:math/0703392 (2007).
- A. Connes, C. Consani and H. Moscovici, Zeta zeros and prolate wave operators, arXiv:2310.18423 (2023).
- A. Connes, C. Consani and H. Moscovici, Zeta spectral triples, arXiv:2511.22755 (2025), not peer reviewed.
- A. Deitmar, Schemes over 𝔽₁, in *Number Fields and Function Fields — Two Parallel Worlds*, Progr. Math. 239, Birkhäuser, 2005, 87–100.
- A. Connes and W. D. van Suijlekom, Quadratic forms, real zeros and echoes of the spectral action, arXiv:2511.23257 (2025).
- H. Davenport and H. Heilbronn, On the zeros of certain Dirichlet series, *J. London Math. Soc.* 11 (1936), 181–185 and 307–312.
- P. Deligne, La conjecture de Weil. II, *Publ. Math. IHÉS* 52 (1980), 137–252.
- C. Deninger, Some analogies between number theory and dynamical systems on foliated spaces, *Doc. Math.* Extra Vol. ICM I (1998), 163–186.
- P. G. L. Dirichlet, Über die Bestimmung der mittleren Werthe in der Zahlentheorie, *Abh. Königl. Preuss. Akad. Wiss. Berlin* (1849), 69 ff.
- V. G. Drinfeld, Elliptic modules, *Math. USSR Sb.* 23 (1974), 561–592.
- V. G. Drinfeld, Moduli varieties of F-sheaves, *Funct. Anal. Appl.* 21 (1987), 107–122.
- P. Erdős, Beweis eines Satzes von Tschebyschef, *Acta Sci. Math. (Szeged)* 5 (1930–1932), 194–198.
- P. Erdős, An asymptotic inequality in the theory of numbers (in Russian), *Vestnik Leningrad. Univ.* 15 (1960), no. 13, 41–49.
- P. Erdős, Some remarks on number theory (in Hebrew), *Riveon Lematematika* 9 (1955), 45–48.
- P. Erdős and E. Szemerédi, On sums and products of integers, in *Studies in Pure Mathematics*, Birkhäuser, 1983, 213–218.
- K. Ford, The distribution of integers with a divisor in a given interval, *Ann. of Math.* (2) 168 (2008), 367–433.
- A. Fujii, An additive problem of prime numbers, *Acta Arith.* 58 (1991), 173–179.
- A. Geroldinger and F. Halter-Koch, *Non-Unique Factorizations: Algebraic, Combinatorial and Analytic Theory*, Pure and Applied Mathematics 278, Chapman & Hall/CRC, 2006.
- J. W. L. Glaisher, On the sums of the inverse powers of the prime numbers, *Quart. J. Pure Appl. Math.* 25 (1891), 347–362.
- D. A. Goldston and H. L. Montgomery, Pair correlation of zeros and primes in short intervals, in *Analytic Number Theory and Diophantine Problems*, Progr. Math., Birkhäuser, 1987, 183–203.
- O. Gorodetsky, K. Matomäki, M. Radziwiłł and B. Rodgers, On the variance of squarefree integers in short intervals and arithmetic progressions, *Geom. Funct. Anal.* 31 (2021), 111–149; arXiv:2006.04060.
- X. Gourdon, The 10¹³ first zeros of the Riemann zeta function, and zeros computation at very large height, preprint, 2004, http://numbers.computation.free.fr/Constants/Miscellaneous/zetazeros1e13-1e24.pdf
- J. Hadamard, Sur la distribution des zéros de la fonction ζ(s) et ses conséquences arithmétiques, *Bull. Soc. Math. France* 24 (1896), 199–220.
- G. H. Hardy and J. E. Littlewood, Some problems of 'Partitio numerorum' III: On the expression of a number as a sum of primes, *Acta Math.* 44 (1923), 1–70.
- H. A. Helfgott, The ternary Goldbach conjecture is true, arXiv:1312.7748 (2013).
- N. M. Katz and P. Sarnak, Zeroes of zeta functions and symmetry, *Bull. Amer. Math. Soc.* 36 (1999), 1–26.
- N. V. Kuznetsov, Petersson's conjecture for cusp forms of weight zero and Linnik's conjecture. Sums of Kloosterman sums, *Math. USSR-Sb.* 39 (1981), 299–342.
- Laurent Lafforgue, Chtoucas de Drinfeld et correspondance de Langlands, *Invent. Math.* 147 (2002), 1–241.
- Vincent Lafforgue, Chtoucas pour les groupes réductifs et paramétrisation de Langlands globale, *J. Amer. Math. Soc.* 31 (2018), 719–891.
- J. C. Lagarias and M. Suzuki, The Riemann hypothesis for certain integrals of Eisenstein series, *J. Number Theory* 118 (2006), 98–122; arXiv:math/0412039.
- R. Laniewski and K. Müller, Pasten's arithmetic derivatives and the decomposition into gains, arXiv:2610.26490 (2026), not peer reviewed.
- J. Lewis and D. Zagier, Period functions for Maass wave forms. I, *Ann. of Math.* 153 (2001), 191–258.
- O. Lorscheid, The geometry of blueprints. Part I: Algebraic background and scheme theory, *Adv. Math.* 229 (2012), 1804–1846.
- H. von Mangoldt, Zu Riemanns Abhandlung „Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse“, *J. Reine Angew. Math.* 114 (1895), 255–305.
- Yu. I. Manin, Lectures on zeta functions and motives (according to Deninger and Kurokawa), *Astérisque* 228 (1995), 121–163.
- R. C. Mason, *Diophantine Equations over Function Fields*, London Math. Soc. Lecture Note Series 96, Cambridge University Press, 1984, doi:10.1017/CBO9780511752490.
- D. W. Masser, Open problems, in W. W. L. Chen (ed.), *Proceedings of the Symposium on Analytic Number Theory*, Imperial College, London, 1985.
- D. H. Mayer, The thermodynamic formalism approach to Selberg's zeta function for PSL(2, ℤ), *Bull. Amer. Math. Soc.* 25 (1991), 55–60.
- H. L. Montgomery, The pair correlation of zeros of the zeta function, in *Analytic Number Theory*, Proc. Sympos. Pure Math. 24, Amer. Math. Soc., 1973, 181–193.
- A. A. Neamah and T. W. Hilberdink, The average order of the Möbius function for Beurling primes, arXiv:1901.06866 (2019); introduction read.
- A. M. Odlyzko, On the distribution of spacings between zeros of the zeta function, *Math. Comp.* 48 (1987), 273–308.
- J. Oesterlé, Nouvelles approches du « théorème » de Fermat, *Séminaire Bourbaki* exp. 694, *Astérisque* 161–162 (1988), 165–186.
- T. Oliveira e Silva, S. Herzog and S. Pardi, Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10¹⁸, *Math. Comp.* 83 (2014), 2033–2060.
- H. Pasten, Arithmetic derivatives through geometry of numbers, *Canad. Math. Bull.* 65 (2022), no. 4, 906–923; arXiv:2106.16165.
- R. C. McPhedran, Zeros of lattice sums: 1. Zeros off the critical line, arXiv:1601.01724 (2016), not peer reviewed.
- H. S. A. Potter and E. C. Titchmarsh, The zeros of Epstein's zeta-functions, *Proc. London Math. Soc.* (2) 39 (1935), 372–384.
- B. Riemann, Ueber die Anzahl der Primzahlen unter einer gegebenen Grösse, *Monatsber. Königl. Preuss. Akad. Wiss. Berlin*, November 1859.
- I. Z. Ruzsa, Beurling integers with lacunarity, arXiv:2311.11127 (2023); read through the statements of the theorems for KS-95.
- N. Snyder, An alternate proof of Mason's theorem, *Elem. Math.* 55 (2000), 93–94.
- W. W. Stothers, Polynomial identities and Hauptmoduln, *Quart. J. Math. Oxford* (2) 32 (1981), 349–370, doi:10.1093/qmath/32.3.349.
- G. Tenenbaum, *Introduction to Analytic and Probabilistic Number Theory*, 3rd ed., Graduate Studies in Mathematics 163, AMS, 2015.
- J. Tits, Sur les analogues algébriques des groupes semi-simples complexes, in *Colloque d'algèbre supérieure*, Bruxelles 1956, Centre Belge de Recherches Mathématiques, Louvain, 1957.
- V. Ufnarovski and B. Åhlander, How to differentiate a number, *J. Integer Seq.* 6 (2003), Article 03.3.4.
- C.-J. de la Vallée Poussin, Recherches analytiques sur la théorie des nombres premiers, *Ann. Soc. Sci. Bruxelles* 20 (1896), 183–256 and 281–397.
- I. M. Vinogradov, Representation of an odd number as a sum of three primes, *Comptes Rendus (Doklady) de l'Académie des Sciences de l'URSS* (1937).
- A. Weil, *Sur les courbes algébriques et les variétés qui s'en déduisent*, Hermann, Paris, 1948.
- A. Weil, Sur les « formules explicites » de la théorie des nombres premiers, *Comm. Sém. Math. Univ. Lund*, tome supplémentaire (1952), 252–265.
- H. Yoshida, On Hermitian forms attached to zeta functions, in *Zeta Functions in Geometry*, Adv. Stud. Pure Math. 21 (1992), 281–325.
- X. Zhu, Weil positivity in compact windows: a finite reduction, certified two-sided bounds, and a Landau–Widom decay law, arXiv:2608.24827 (2026), not peer reviewed.
