# Çarpım Tablosunun İki Lifi: Klasik Asal Sayılar Kuramının Bir Haritası

*Türkçe okuma sürümü, 2026-12-11. İngilizce asıl metin: [`paper/en/two-fibers.md`](../en/two-fibers.md). İskelet ve 1–2. bölümler yazıldı.*

## Özet (taslak)

Çarpım tablosu iki ayrı düzey kümesi ailesi taşır: *çarpma lifleri* {(i, j) : ij = n} ve *toplama lifleri* {(i, j) : i + j = s}. Bu yazı, klasik asal sayılar kuramının büyük bir kısmının bu iki lif üzerine sorulan sorular olarak düzenlenebileceğini gösteriyor:
- asallar çarpma liflerinin boşluklarıdır;
- bu lifleri saymak bölen fonksiyonuna, Erdős'ün çarpım tablosu problemine, Möbius tersine, Euler çarpımına ve zeta fonksiyonunun sıfırlarına götürür;
- toplama lifleri Goldbach'a ve Hardy–Littlewood tekil serisine götürür;
- zor problemler iki lifin buluştuğu yerde durur: abc sanısından Mason–Stothers'a ve Pasten'in aritmetik türevlerine kadar.

**Bu yazıdaki hiçbir sonuç yeni değildir.** Sunulan şey, bu sonuçların türetilebildiği tek bir nesne ve okurun kendisinin koşturabileceği kısa hesaplardır.

## Yazının planı

| § | Başlık | Ana klasik sonuçlar | Şekil | Depodaki kaynak |
|---|---|---|---|---|
| 1 | Tablo ve iki lifi | d(n), boşluk olarak asallar, köşegende kareler, ij = N hiperbolü, Erdős–Ford | Şekil 1: boşluklar ve liflerle tablo | 01 §1 |
| 2 | Çarpma lifleri, elementer | Sundaram eleği; yalnızca a/d oranı önemli; indirgenemez ≠ asal (Hilbert monoidi) | — | 01 §2 ve eki |
| 3 | Çarpma lifleri, analitik | Dirichlet bölen problemi; Möbius tersi; Euler çarpımı; π(x) − li(x) spektrumunda ζ'nin sıfırları | Şekil 2: γ_k ile spektrum | 01 §4–7 |
| 4 | Radikal | Σ rad(n) ~ C x²/2; hata terimi γ/2'yi taşır | Şekil 3: γ_k/2 ile spektrum ve sıfır kopyaları | 22 (KS-14a/c) |
| 5 | Toplama lifleri | Goldbach lifi; spektrum ve moiré bantları Hardy–Littlewood'un ötesinde bilgi taşımaz | Şekil 4: r → 1'de moiré bantları | 04, 24 |
| 6 | Liflerin buluştuğu yer | abc ve kalite; 𝔽_p[t]'de Mason–Stothers; aritmetik türev ve toplamsallık kusuru; Pasten | Şekil 5: kalite, ℤ ile 𝔽_p[t] | 21–23 |
| 7 | Neden: eksik boyut | Weil ve C × C; 𝔽₁ ve blueprint'ler; toplam–çarpım olgusu | — | 01 §8–9, 09 |
| — | Yöntem üzerine bir not | Önkayıtlı hesaplar ve saklanan çürütmeler; yapay zekâ desteğinin beyanı | — | 25, README |

Her bölüm aynı kalıbı izler: **tablo üzerinde bir soru → bilinen cevap (atıfla) → kısa bir hesap ya da şekil.**

---

## 1. Tablo ve iki lifi

Pozitif tamsayıları bir karenin üst kenarına ve sol kenarına yazın, (i, j) hücresine de ij çarpımını koyun. Bu tabloyu her öğrenci görmüştür. Daha az fark edilen şey, tablonun aritmetiğin iki işlemini birden taşıdığıdır: her hücrenin bir *değeri* (ij) vardır, ve her hücre bir *ters köşegen* (i + j) üzerinde durur. Aynı değeri taşıyan hücrelerin kümesine **çarpma lifi**, aynı ters köşegendeki hücrelerin kümesine **toplama lifi** diyoruz:

$$M_n = \{(i,j) : ij = n\}, \qquad A_s = \{(i,j) : i + j = s\}.$$

İki aile çok farklı davranır. Toplama lifleri olabildiğince düzenlidir: A_s tam s − 1 hücre içerir, s − 1'e kadar her satırda bir tane. Çarpma lifleri ise düzensizdir: M_n, n'nin bölen sayısı kadar, yani d(n) hücre içerir. d(n) bir asalda 2'dir, n = 720720 = 2⁴·3²·5·7·11·13'te 240'a çıkar, sonraki asalda yeniden 2'ye düşer. Yazının geri kalanının neredeyse tamamı, düzensiz aileyi anlamaya, sonra da onun düzenli aileye göre nasıl durduğunu anlamaya çalışıyor.

**Asallar boşluklardır.** İlk satırı ve ilk sütunu silin; böylece 1 artık çarpan olarak kullanılamaz. Bir n ≥ 2 sayısı şimdi d(n) − 2 kez görünür, çünkü 1·n ve n·1 yazılışları gitmiştir. Hiç görünmemesi, tam olarak d(n) = 2 olması, yani n'nin asal olması demektir:

$$\{2, \dots, N\} \setminus \{ij : 2 \le i, j \le N\} = \{N\text{'ye kadar asallar}\}.$$

Bu elbette asalın tanımının başka bir dille söylenişi, ve sayımı hesaplamak deneme bölmesinden ucuz değil. Aslında Eratosthenes eleğinin kendisi: her i'nin katlarını silmek, küçültülmüş tablonun i. satırını silmektir. Değeri, verdiği bakış açısında. Asal, özel bir niteliği olan bir sayı değildir; *tablonun boşluk bıraktığı bir yerdir*.

**Kareler köşegendedir.** Tablo simetriktir: (i, j) ve (j, i) hücreleri aynı değeri taşır. Bu yüzden n'nin bölenleri ikişer hücre halinde eşleşir. Tek istisna i² = n olan bölen: onun hücresi köşegende durur ve kendisiyle eşleşir. Dolayısıyla d(n), tam olarak n bir tam kare olduğunda tektir. Bu sonuç doğrudan resimden okunur.

**Hiperbol.** N'yi sabitleyin ve hangi hücrelerin en fazla N değerini taşıdığına bakın. Bunlar ij ≤ N olan hücrelerdir; onları daha büyük değerlerden ayıran sınır ij = N hiperbolüdür. N'ye kadar her sayı bu hiperbolün altında görünür, üstündeki her değer ise işe yaramayacak kadar büyüktür. Hiperbolün altındaki hücreleri saymak, n ≤ N olan bütün M_n çarpma liflerini birden saymaktır:

$$\sum_{n \le N} d(n) = \#\{(i,j) : ij \le N\} = \sum_{i \le N} \Big\lfloor \frac{N}{i} \Big\rfloor.$$

Hiperbol köşegene göre simetriktir ve köşegeni i = j = √N'de keser. Bu yüzden altındaki bölge, i ≤ √N şeridinin iki kopyasıdır; iki kopya √N × √N'lik bir karede çakışır:

$$\sum_{n \le N} d(n) = 2\sum_{i \le \sqrt N} \Big\lfloor \frac{N}{i} \Big\rfloor - \lfloor \sqrt N \rfloor^2 = N \log N + (2\gamma - 1)N + O(\sqrt N).$$

Bu, Dirichlet'nin hiperbol yöntemidir [Dirichlet 1849]. Hata teriminin büyüklüğü (Dirichlet'de √N; o günden beri iyileştirildi ama N^{1/4+ε} olduğu hâlâ bilinmiyor) Dirichlet bölen problemidir. Aynı kare, elekten herkesin bildiği bir olguyu da açıklıyor: N'ye kadarki boşlukları bulmak için i ≤ √N satırlarını silmek yeter, çünkü hiperbolün altında i, j ≥ 2 olan her hücrenin küçük koordinatı en fazla √N'dir. 3. bölüm bu sayımdan başlıyor.

**Logaritma: bir lif ötekine dönüşüyor.** Satır ve sütunları i ve j ile değil, u = log i ve v = log j ile etiketleyin. O zaman ij = n, u + v = log n olur: her çarpma lifi bir toplama lifine dönüşür, ij = N hiperbolü de u + v = log N doğrusuna. Çarpım tablosu bir toplama tablosu olmuştur. Logaritma cetvellerinin ve hesap cetvelinin arkasındaki fikir budur. Aşağıdaki analitik bölümlerin u = log x değişkeninde çalışmasının nedeni de budur.

Öyleyse iki lif, iki ayrı koordinat sisteminde görülen aynı şeymiş gibi görünüyor. Değil, ve nedeni bütün yazının ipliği. Yeni koordinatlarda satırlar log 1, log 2, log 3, … noktalarında durur ve bu noktalar eşit aralıklı değildir: log(n + 1) − log n aralıkları 1/n gibi küçülür. Çarpma liflerinin düzensizliği ortadan kalkmamış, satırların konumlarına taşınmıştır. Tamsayılar toplama için eşit aralıklıdır, logaritmaları değildir; hiçbir koordinat değişikliği bir nokta kümesini iki işlem için birden eşit aralıklı yapmaz. Yani toplama liflerini ya da çarpma liflerini düzleştirebilirsiniz, ikisini birden değil. İki işlemin bir arada göründüğü her soru, başta Goldbach ve abc, tam olarak bu uyumsuzlukta durur.

Zeta fonksiyonunun sıfırları da bu uyumsuzluktan gelir. log n konumlarının bir fonksiyonu, u'daki Fourier dönüşümüyle incelenir; log n noktalarının Fourier dönüşümü ise n^{−it} toplamı, yani dikey bir doğru üzerinde ζ'dir. 3. ve 4. bölümler spektrumları bu yüzden u = log x'te ölçüyor.

**Tabloda kaç farklı değer var?** N × N tablonun N² hücresi var, ama farklı değerlerin sayısı çok daha az. Erdős bunun kaç olduğunu sordu ve farklı değerlerin oranının 0'a gittiğini gösterdi [Erdős 1955, 1960]. Kesin mertebeyi Ford buldu [Ford 2008]:

$$|\{ij : 1 \le i, j \le N\}| \asymp \frac{N^2}{(\log N)^{c}(\log\log N)^{3/2}}, \qquad c = 1 - \frac{1 + \log\log 2}{\log 2} \approx 0{,}086.$$

Yani tablodaki değerlerin neredeyse hepsi tekrar ediyor: çarpma lifleri yalnızca düzensiz değil, aynı zamanda yoğun biçimde kümelenmiş. Ford'un üssünün arkasında, tipik bir tamsayının kaç asal çarpanı olduğuna dair Erdős–Kac resmi var; aynı temayla 3. bölümde karşılaşacağız.

**İki soru.** Yazının geri kalanı tabloya iki tür soru soruyor.

- *Çarpma lifleri boyunca:* boşluklar (asallar) nasıl dağılır, lifler ortalamada ne kadar büyüktür? Bu soru Möbius tersi ve Euler çarpımı üzerinden zeta fonksiyonunun sıfırlarına götürür (2–4. bölümler).
- *Toplama lifleri boyunca:* boşluklar belli bir ters köşegenle nasıl kesişir? A_s'nin iki koordinatı da asal olan hücrelerinin sayısı, s'nin Goldbach sayısıdır (5. bölüm).

En derin açık problemler bu iki soru türünün buluştuğu yerde duruyor: a ile b aynı toplama lifindeyken, a, b ve c = a + b'nin çarpma yapısı nasıl olabilir? Bu abc sanısıdır ve 6. bölümün konusudur.

**1. bölümü yeniden üretmek.** Boşluk ve köşegen ifadeleri birkaç satırla kontrol edilebilir; depodaki `code/s01_carpim_tablosu_asallik.py` dosyasına bakın.

![Şekil 1](../fig/figure1-tr.png)

*Şekil 1.* İlk satırı ve sütunu silinmiş tablo (satır ve sütunlar 2…30). Kırmızı: M₁₂ lifi. Mavi: A₁₄ ters köşegeni. Yeşil: ij = 30 hiperbolü. Alt şerit: 30'a kadarki asallar; hiçbiri bir hücrenin değeri değil. `paper/fig/sekil1_tablo.py` ile üretildi.

---

## 2. Çarpma lifleri, elementer

Çarpma liflerine sorulabilecek ilk soru şu: satırlar ve sütunlar 1, 2, 3, … değil de başka bir aritmetik dizi olursa ne olur? Bu bölümdeki cevapların hepsi elementer, ve biri eski. Birlikte, 1. bölümdeki "boşlukların" bir çarpma yapısı içindeki *konumun* özelliği olduğunu gösteriyorlar. Bunun hikâyenin tamamı olmadığına da ilk kez burada bakıyoruz.

**Aritmetik diziler ve Sundaram eleği.** Tablonun iki kenarına a_n = a + (n − 1)d dizisini koyun. İki terimin çarpımı ne zaman yine aynı dizinin bir terimi olur, ve hangisi? u = i − 1, v = j − 1 yazarak:

$$(a + ud)(a + vd) = a + md \iff m = \frac{a(a-1)}{d} + a(u+v) + duv.$$

Dolayısıyla tablo tam olarak **d, a(a − 1)'i böldüğünde** kendi üzerine kapanır. O zaman bileşik terimler, bazı u, v ≥ 0 için indisi m + 1 olanlardır (1. bölümdeki gibi ilk satır ve sütun silinmiş olarak). a = 1, d = 2 için dizi tek sayılardır ve koşul m = u + v + 2uv olur. Bu biçimdeki bütün indisleri atınca geriye tam olarak tek asalların indisleri kalır. Bu, Sundaram eleğidir [Aiyar 1934]. Genel formül, Sundaram yapısının başka modüllere bilinen genellemesinin kapalı biçimde yazılmış halidir.

**Yalnızca oran önemli.** Şimdi adım d herhangi bir reel sayı olsun, örneğin 0,001, ve çarpımları d biriminde ölçelim: x ⋆ y = xy/d. Her terim d·(r + n − 1) biçiminde yazılabilir, r = a/d, ve d sadeleşir:

$$\frac{d(r+u)\cdot d(r+v)}{d} = d\,(r+m) \iff m = r(r-1) + r(u+v) + uv.$$

Bu, her u ve v için tam olarak r tamsayı olduğunda tamsayıdır. Yani d ne olursa olsun, tablo r'den başlayan tamsayıların çarpım tablosudur, yalnızca başka bir birimle yazılmış. r = 1 için boşluklar d = 0,001'de de, d = √2'de de, d = π'de de asal indislerde durur. r = 2 için n + 1'in asal olduğu n indislerinde dururlar. r = 3/2 için hiçbir çarpım diziye düşmez. Yukarıdaki d | a(a − 1) koşulu, bu ifadenin tamsayı birimlerle yazılmış halidir. Demek ki boşluk, bir sayının büyüklüğünün ya da yazıldığı birimin değil, çarpma yapısı içinde tuttuğu yerin özelliğidir.

**İndirgenemez, asal değildir.** Aynı hesap daha az tanıdık bir tablo da veriyor. r = 10 alın: satırlar ve sütunlar 10, 11, 12, … olur ve iki elemanın çarpımı yine tabloda bir elemandır. Bu tablonun boşlukları, iki elemanın çarpımı olmayan elemanlardır. 10'dan 99'a kadar her eleman bir boşluktur, çünkü en küçük çarpım 100'dür. 100'ün üstünde de pek çok bileşik sayı boşluktur: 102 = 6 · 17, ama 6 tabloda yok. Ve boşluklara ayrışma tek değildir:

$$180 = 10 \cdot 18 = 12 \cdot 15,$$

dört çarpanın dördü de tablonun boşlukları. Bu, Hilbert'in 4'e bölümünden 1 kalan sayılar monoidindeki ({1, 5, 9, 13, …}) olgunun aynısı: orada 441 = 9 · 49 = 21 · 21, ve 9, 21, 49'un hepsi indirgenemez. Çarpanlara ayırmanın tekliğinin böyle bozulması koca bir kuramın konusu [Geroldinger–Halter-Koch 2006].

"Asal" sözcüğü sessizce ikiye ayrılmış oldu. Bir eleman, başka iki elemanın çarpımı değilse **indirgenemezdir**: bu tablonun boşluğudur, ve her böyle tablonun boşlukları vardır. Bir çarpımı böldüğünde mutlaka çarpanlardan birini bölüyorsa **asaldır**: çarpanlara ayırmayı tek yapan budur. Pozitif tamsayıların tam tablosunda iki kavram çakışır. Bunun standart ispatı Öklid lemmasıdır; o da Öklid algoritmasından, yani **çıkarmadan** geçer. 10'dan başlayan tabloda çıkarma kümenin dışına taşar ve ispatın yürüyeceği yer kalmaz.

Bütün yazının teması ilk kez burada görünüyor. Çarpma lifleri tek başlarına boşlukların *nerede* olduğunu belirler. Boşlukların asal gibi davranması, yani ayrışmanın tek olması, tamsayıların toplama yapısını zaten gerektirir. 6. bölüm aynı bağımlılıkla çok daha keskin bir biçimde karşılaşacak.

**2. bölümü yeniden üretmek.** Kapanış koşulu ve bileşik indis formülü, sekiz (a, d) çifti için kaba kuvvetle karşılaştırılıyor: `code/s02_aritmetik_dizi_genelleme.py`. Reel adım ve kaydırılmış tablo ifadeleri, depodaki 01. yazının §2 ekinde tam kesirli aritmetikle hesaplanıyor.

---

## 3–7. Yazılacak

## Yöntem üzerine bir not (taslak)

Bu yazının arkasındaki hesaplar önkayda alındı: tahminler, eşikler ve çürütme koşulları her koşudan önce yazıldı, çürüyen hipotezler saklandı. Protokoller, kod ve sonuçlar, hash'lerle birbirine bağlı olarak eşlik eden depoda duruyor. Türetmeler, kod ve denetim bir yapay zekâ modelinin (Claude, Anthropic) desteğiyle yapıldı; sorular, yön ve her ifadenin sorumluluğu yazara aittir.

## Kaynaklar (tamamlanacak)

İngilizce metindeki kaynak listesiyle aynı.
