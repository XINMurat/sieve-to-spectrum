# Boşluk tanımı: önermeler ve kanıtlar

*`bosluk-tanimi.md` notunun eşi. O not dört koşunun ne ölçtüğünü anlatıyor. Bu not neyin kanıtlanabildiğini söylüyor, kanıtlıyor ve kanıtın nerede durduğunu belirtiyor. 2026-12-16'da asistan tarafından yazıldı; **bir matematikçi tarafından denetlenmedi**. Her önerme sayısal bir sınamayla eşlendi (KS-96, `audit/ks96-protocol-2026-12-16.md`); on sınamanın onu da geçti (`audit/ks96-results/`). Bu, önermelerin denenen büyüklüklerde çürütülemediğini gösterir, hiçbir şeyi kanıtlamaz. Yenilik iddia edilmiyor: kanıtların her biri birkaç satır ve biliniyor olabilirler. İngilizcesi: `../en/gap-definition-proofs.md`.*

Gösterim. Bir dizi, 1'den büyük reel sayıların sonlu artan bir listesidir. ε > 0 toleransıyla bir x elemanı, y ve z elemanları için |yz − x| ≤ ε oluyorsa **örtülüdür**; değilse **boşluktur**. a ≥ 1, b ≥ 1 ve a² ≡ a (mod b) için M(a,b), n ≡ a (mod b) olan n > 1 tam sayılarının kümesidir; çarpmaya kapalıdır. n'nin bir **çarpanlaması**, MN = n olan bir M ≤ N eleman çiftidir.

## A. Bir kongrüans monoidini germek

M(a,b)'yi, onun bir X elemanını ve |η| < 1 olan bir η'yı sabitleyin. Gerilmiş dizi, a + bk ∈ M(a,b) ve a + bk ≤ X olan k'ler için x_k = a + b(1 + η)k'dir; yani X, eşi dizide bulunan en büyük tam sayıdır. x_k, a + bk tam sayısının *eşidir*; n'nin eşi için x(n) yazılır.

**Önerme 1 (ıskalama).** M(a,b)'nin M, N elemanları için

  x(M)·x(N) − x(MN) = η·[(1 + η)(M − a)(N − a) − a(a − 1)].

*Kanıt.* d = b(1 + η), M = a + bm, N = a + bn olsun. x(M)x(N) = a² + ad(m + n) + d²mn. MN'nin indisi k = (a² − a)/b + a(m + n) + bmn'dir; a² ≡ a mod b olduğundan tam sayıdır. Dolayısıyla x(MN) = a + (1 + η)(a² − a) + ad(m + n) + bd·mn. Çıkarınca x(M)x(N) − x(MN) = −η(a² − a) + (d² − bd)mn = −ηa(a − 1) + η(1 + η)b²mn; b²mn = (M − a)(N − a). ∎

Bu niceliğe μ(M, N) diyelim.

**Önerme 2 (kuralın kesin olduğu aralık).** ε < b/2, X ≥ b ve

  3|η|(X + b) ≤ b − 2ε  (H)

olsun. O zaman x(n) elemanı, ancak ve ancak n'nin |μ(M, N)| ≤ ε olan bir çarpanlaması varsa örtülüdür.

*Kanıt.* "Varsa örtülüdür" yönü hiçbir varsayım istemez: x(M)x(N), x(n)'ye ε içinde. Öbür yön için y = x(M)x(N) iki elemanın herhangi bir çarpımı olsun. (M − a)(N − a) + a(a − 1) ≤ MN olduğu görülür; dolayısıyla |μ(M, N)| ≤ |η|(1 + |η|)MN ≤ 2|η|MN.

*MN ≤ X durumu.* MN bir elemandır, eşi x(MN)'dir ve y ona |μ| ≤ 2|η|X içindedir. Ardışık elemanlar arası uzaklık b(1 + η) olduğundan y, başka her elemandan b(1 − |η|) − 2|η|X'ten uzaktır. (H) gereği 2|η|X ≤ (2/3)(b − 2ε) ve (X ≥ b kullanılarak) b|η| ≤ (b − 2ε)/6; yani o uzaklık b − (5/6)(b − 2ε) > ε'dan büyüktür. Demek ki y bir elemana ε içindeyse o eleman x(MN)'dir ve |μ(M, N)| ≤ ε.

*MN > X durumu.* MN ve X ikisi de a mod b'ye denk olduğundan MN ≥ X + b. Her x(M) ≥ (1 − |η|)M olduğundan y ≥ (1 − 2|η|)(X + b); her eleman ise en çok (1 + |η|)X. Fark en az b − 3|η|(X + b) ≥ 2ε > ε. Yani y hiçbir elemana ε içinde değil. ∎

(H)'nin dışında "varsa örtülüdür" yönü yine geçerli; öbür yön *rastlantılar* yüzünden bozulabilir (bir çarpımın, eşi olmayan bir elemanın yanına düşmesi). Koşular bunların ne kadar seyrek olduğunu ölçtü; haklarında hiçbir şey kanıtlanmadı.

**Sonuç 2.1 (korunan çarpanlama).** a > 1 ve n = a·N (N bir eleman) ise |μ(a, N)| = a(a − 1)|η|, n'nin büyüklüğü ne olursa olsun. Dolayısıyla a(a − 1)|η| ≤ ε iken böyle her n örtülüdür; X üzerinde varsayım gerekmez.

**Sonuç 2.2 (periyodik monoid bir anda düşer; bir koşulla).** a > 1 ve a | b olsun. Hartzer–O'Neill teoremine göre indirgenebilir elemanlar tam olarak a² mod ab'ye denk olanlardır ve her biri a çarpı bir elemandır. Ayrıca b²(1 − |η|) ≥ 2a(a − 1) olsun. O zaman (H) altında: a(a − 1)|η| ≤ ε ise her indirgenebilir örtülüdür; a(a − 1)|η| > ε ise hiçbiri örtülü değildir.

*Kanıt.* İlk yarı Sonuç 2.1. İkinci yarı için: M > a olan bir çarpanlamada (M − a)(N − a) ≥ b², dolayısıyla |μ| ≥ |η|[(1 − |η|)b² − a(a − 1)] ≥ a(a − 1)|η| > ε; M = a olan çarpanlamada |μ| = a(a − 1)|η| > ε. Önerme 2 uygulanır. ∎

*Koşul gerekli.* 3'ün katlarından oluşan M(3,3)'te 36 = 6·6 için μ(6, 6) = η[9(1 + η) − 6] ≈ 3η; bu, 3·12 çarpanlamasının 6η'sının yarısı. Yani 36 ortak eşikten sonra da dayanıyor. M(7,42) koşulu sağlıyor (42²'ye karşı 84).

## B. Rastgele bozulma

Tam sayılardan oluşan bir dizinin her n elemanı n + e_n ile değiştirilir; e_n'ler bağımsız ve [−δ, δ] üzerinde düzgün dağılmıştır.

**Önerme 3 (tek çarpanlama, kesin).** n = M·N, M < N ve

  (M + 1)δ + ε ≤ δ(N − δ)  (H′)

olsun. Bu çarpanlamanın n'yi örtme olasılığı, yani P(|(M + e_M)(N + e_N) − (n + e_n)| ≤ ε),

  (ε / 2δ²)·ln((N + δ)/(N − δ)) = (ε / Nδ)·(1 + δ²/3N² + …)

değerine eşittir.

*Kanıt.* Fark Δ = e_M·(N + e_N) + M·e_N − e_n. e_N ve e_n sabitlenince Δ, merkezi c = M·e_N − e_n ve yarı uzunluğu δ(N + e_N) olan bir aralıkta düzgün dağılır. |c| ≤ (M + 1)δ olduğundan (H′), [−ε, ε]'u bu aralığın içine yerleştirir; koşullu olasılık ε/(δ(N + e_N)) olur. e_N üzerinden ortalama (ε/δ)·(1/2δ)·∫ dt/(N + t) verir ([−δ, δ] üzerinde). ∎

**Sonuç 3.1 (2 sabiti).** δ/N'de birinci mertebeye kadar olasılık ε/(Nδ)'dır; bu δ = 2ε/N'de ½ olur. (H′) orada N ≥ 2M + 2 + 2δ iken sağlanır. Yani tek çarpanlaması olan ve N ≥ 2M + 2 sağlayan bir sayıda, o çarpanlamanın sayıyı denemelerin yarısında örttüğü bozulma 2ε/N'dir.

**Önerme 3′ (kare).** n = M², M > δ ve δ + ε ≤ 2Mδ − δ² olsun. M·M çarpanlamasının n'yi örtme olasılığı ε/(2δ·√(M² + δ + ε)) ile ε/(2δ·√(M² − δ − ε)) arasındadır.

*Kanıt.* Δ = f(e_M) − e_n, f(e) = 2Me + e², [−δ, δ]'da artan. Sabit e_n için uygun e_M'ler f⁻¹(e_n − ε) ile f⁻¹(e_n + ε) arasındaki aralıktır; varsayım bu aralığı [−δ, δ]'nın içinde tutar. f⁻¹(y) = −M + √(M² + y) ve aralığın uzunluğu ε/√(M² + δ + ε) ile ε/√(M² − δ − ε) arasındadır. 2δ'ya bölünür. ∎

Yani bir kare, uzun kenarı 2M olan bir çarpanlama gibi davranır; notlarda w bu yüzden öyle tanımlandı.

**Not 3.2 (kareye yakın çarpanlamalar; yalnızca birinci mertebe).** M ≤ N ≤ 2M ise, e_n ve ikinci mertebe terim atılınca S = N·u₁ + M·u₂ kalır; dağılımı bir yamuktur ve P(|S| ≤ ε) = ½ şurada olur:

  δ = ε / (N + M − √(2MN)).

O zaman δ·N/ε = N/(N + M − √(2MN)); N = 2M'de 2'den, N M'ye yaklaşırken 1/(2 − √2) ≈ 1,71'e iner. Bu, e_n terimi ihmal edilmiş bir birinci mertebe ifadesidir; tam Δ hakkında bir teorem değildir.

**B bölümünde kanıtlanmayanlar.** (i) *Birden çok çarpanlama.* n'nin örtülme olasılığı, çarpanlamalarının olasılıklarının en büyüğünden küçük değildir; olaylar e_n'yi paylaşır, bağımsız değildir ve bir formül önerilmiyor. Sabitin çarpanlama sayısıyla ölçülen artışı (2,1; 2,3; 2,6; 3,2) bir gözlemdir. (ii) *Rastlantılar.* A bölümündeki gibi.

## C. Reel çarpımsal sistemler

Bir sistem, 1'den büyük reel üreteçlerin bütün sonlu çarpımlarının, bir sınıra kadar listelenmiş kümesidir. Bileşikleri, en az iki üretecin çarpımlarıdır. Her bileşik her ε'da örtülüdür. Bir üreteç, bir bileşik ona ε içindeyse **yanlış okunur**.

**Önerme 4 (sınırlı aralık kesin okuma verir).** Sistemin farklı elemanları her zaman ε'dan uzaksa, ε toleransında hiçbir üreteç yanlış okunmaz.

*Kanıt.* Bir üretece ε içindeki bir bileşik, ε içinde iki farklı eleman demektir. (Bir bileşik bir üretece *eşitse* o üreteç indirgenemez değildir ve tablonun ona örtülü demesi doğrudur.) ∎

Bu, ε < 1 için tam sayılara ve p^c'lerle üretilen {n^c}, c > 1 sistemine uygulanır.

**Önerme 5 (tam sayıların yakınında okuma bir büyüklüğe kadar kesindir).** Üreteçler tek asallar ve α = 2 + h, 0 < h < 1 olsun; ε < 1. Bir tek asal g yanlış okunuyorsa

  (h/α)·(g + ε)·log_α(g + ε) ≥ 1 − ε.

*Kanıt.* Bileşikler, g'den en az 2 uzaktaki tek bileşik tam sayılar ve k ≥ 1, m tek olmak üzere y = α^k·m sayılarıdır. E = 2^k·m çift bir tam sayıdır. Ortalama değer teoremiyle 0 < α^k − 2^k ≤ k·h·α^(k−1), dolayısıyla 0 < y − E ≤ (kh/α)·y. |y − g| ≤ ε ise, g tek olduğundan |g − E| ≥ 1 ve y − E ≥ 1 − ε. Buradan (kh/α)·y ≥ 1 − ε; ayrıca k ≤ log_α y ve y ≤ g + ε. ∎

Yani sabit bir G sınırı için, h·G·log₂G yaklaşık 2'nin altına inince G'nin altındaki her tek asal doğru okunur; sabit h için ilk hata 1/(h·log(1/h)) mertebesinden önce gelemez.

**Önerme 6 (tek bir kuvvet üzerinden oran; klasik bir teorem kullanır).** Aynı üreteçler, α > 1 herhangi bir reel sayı, ε < ½. α^k irrasyonel olan bir k ≥ 1 sabitleyin. g ≤ G tek asalları içinde, m tek olmak üzere bir α^k·m'ye ε içinde olanların payı, G büyürken ε/α^k'ya yaklaşır.

*Kanıt.* Bir tek m için |α^k·m − g| ≤ ε olması, (g/α^k − 1)/2'nin bir tam sayıya ε/(2α^k) içinde olması demektir. Vinogradov teoremine göre irrasyonel θ için θg sayıları (g asal) mod 1 düzgün dağılır; θ = 1/(2α^k) alınır. İlgili kümenin ölçüsü ε/α^k'dır. ∎

(Teorem bellekten aktarıldı, kaynağına bakılmadı.)

**Sonuç 6.1 (kapanan bir durum).** α² tek bir tam sayı ve α irrasyonelse (α = √5 gibi), yanlış okunan tek asalların payı tam olarak ε/α'ya yaklaşır.

*Kanıt.* Çift k için α^k·m tek bir tam sayıdır; g'ye uzaklığı 0 ya da en az 2'dir ve 0 yalnızca sonlu sayıda g için olur (√5 için yalnızca g = 5 = α²). Tek k = 2j + 1 için α^k·m = α·(α^(2j)·m) ve α^(2j)·m tektir; yani k = 1'de zaten sayılmış bir sayıdır. Dolayısıyla yanlış okunan asallar, sonlu sayıda istisna dışında, Önerme 6'nın k = 1 durumundakilerdir. ∎

KS-95'te sonradan bulunan 0,553·ε/(α − 1) değeri budur.

**C bölümünde kanıtlanmayanlar.** (i) *Tam oran ε/(α − 1).* Önerme 6, irrasyonel α için limit pay hakkında ε/α alt sınırını verir. k üzerinden toplam, ε² mertebesinde örtüşmeler dışında ε/(α − 1)'i düşündürür; kanıtlamak için düzgün dağılımın k'de (yaklaşık log G'ye kadar) düzgün olması ve farklı k'ler için ortak olması gerekir. Denenmedi. (ii) Her üreteci reel olan sistemler için *1 − exp(−2ε·ρ) formülü* bir modeldir (bileşikler, üreteçlerden bağımsız, ρ yoğunluklu bir Poisson süreci gibi yerleşmiş). KS-95'in beş sistemine %3 içinde uyuyor; bir teorem değil. (iii) Tam sayılardan oluşmayan bir reel sistemin aralıklarının hem alttan hem üstten sınırlı olup olamayacağı Lagarias'ın sorusudur ve Ruzsa'nın bir sanısı var; buradaki hiçbir şey ona dokunmuyor.

## Özet

| Ölçülen yasa | Bu nottan sonraki durum |
|---|---|
| Germe: ıskalama formülü | Kanıtlandı, kesin (Önerme 1). |
| Germe: "örtülü ⟺ en küçük ıskalama ≤ ε" | (H) aralığında kanıtlandı (Önerme 2); dışında yalnızca bir yönü. |
| Periyodik monoidin tek eşikte düşmesi | a, b üzerinde bir koşulla kanıtlandı (Sonuç 2.2); koşulsuz yanlış (M(3,3)). |
| Rastgele bozulma: δ ≈ 2ε/w | Tek çarpanlama ve N ≥ 2M + 2 için, ayrıca kareler için kanıtlandı (Önerme 3, 3′, Sonuç 3.1). Kareye yakın çarpanlamalar için birinci mertebe formül. Birden çok çarpanlama: kanıtlanmadı. |
| Bileşik boşlukların asal gibi davranması | Doğrudan: tanım dizinin dışındaki bölenlere hiç başvurmuyor. |
| Sınırlı aralık, yanlış okuma yok | Kanıtlandı, basit (Önerme 4). |
| Tam sayıların yakınında bir büyüklüğün altında kesin okuma | Açık bir sınırla kanıtlandı (Önerme 5). |
| Yanlış okuma oranı ε/(α − 1) | ε/α alt sınırı Vinogradov teoreminden kanıtlandı; α² tek tam sayıyken kesin değer kanıtlandı (Sonuç 6.1); genel değer kanıtlanmadı. |
| Yanlış okuma oranı 1 − exp(−2ερ) | Bir model. Kanıtlanmadı. |
