# Kıyas tohumu: asal × asal Fermat bölümü tablosu (2026-12-13)

## Sorun

Her asal p için Fermat bölümü q_p, mod p'de bir logaritma gibi davranır:

q_p(ab) = q_p(a) + q_p(b) (mod p).

Bu yüzden q_p tamamen asallardaki değerleriyle belirlenir. Böylece Şekil C'nin (anlatım sayfası) bütün düzensizliği tek bir tabloya iner: Q(p, ℓ) = q_p(ℓ)/p.

Soru: Bu tablonun satırları ya da sütunları arasında, rastgele bir modelin ötesinde bir bağıntı var mı?

## Üretim

- Operatörler: O1 (kıyas: her asalın kendi logaritması, olağan log ise "sonsuzdaki asal") ve O2 (ters çevirme: satır yerine sütun, yani q_p(ℓ) yerine q_ℓ(p)).
- Model: claude-opus-5-5; tohum: fresh.
- Çürütülmüş örüntüler: KS-29/30/31 (Λ'dan saf yoldan kurulan matrisler asallara özgü iz göstermedi).

## Literatür (web taraması, 2026-12-13; künye düzeyinde, makaleler okunmadı)

- **Heath-Brown:** Ardışık u blokları için q_p(u)/p asimptotik olarak düzgün dağılır. Bu bilgi Ostafe–Shparlinski'deki atıftan alındı; uzunluk koşulu doğrulanmadı.
- **Ostafe–Shparlinski** (arXiv:1001.1504): Fermat bölümlerinin sözde-rastgeleliğini ve ortak dağılımını inceliyor.
- **Shparlinski** (arXiv:1104.3909): asallar üzerinden ortalamalı üstel toplamlar.
- **Chang:** asallardaki Fermat bölümleri üzerinde karakter toplamları.
- **Bourgain–Ford–Konyagin–Shparlinski:** Fermat bölümlerinin p'ye bölünebilirliği.

**Sonuç:** Tek bir p için ℓ üzerindeki dağılım iyi çalışılmış. "Karşılıklı" (reciprocal) çift olan q_p(ℓ) ile q_ℓ(p) arasındaki ilişkiye dair bir kaynak bu taramada bulunamadı. Bunun yokluğu da doğrulanmadı.

## T1. Karşılıklılık: q_p(ℓ)/p ile q_ℓ(p)/ℓ arasında ilişki yok `[H-aday]`

### İddia (ezber tahmin)

p < ℓ ≤ 3000 olan asal çiftleri için:

- (q_p(ℓ)/p, q_ℓ(p)/ℓ) çiftlerinin korelasyonu, sütunları karıştırılmış 200 kontrolün 1.–99. yüzdelik bandının içinde kalır.
- 10×10 kutulu 2B histogram, düzgün dağılımdan ayırt edilemez (χ², p > 0,01).

### İllet

Kuadratik karşılıklılıkta (p/ℓ) ile (ℓ/p) birbirine bağlıdır. Fermat bölümü de bir "p-yönlü türev". Karşılıklı çiftte bir bağ, iki asalın logaritmalarının birbirine bağlandığı ilk yer olurdu.

### Kırılma noktası

- Kuadratik karşılıklılık, mod p'deki çarpımsal karakterlerle ilgili.
- Fermat bölümü ise mod p² bilgisi taşıyor.
- Benzerlik yalnızca biçimsel olabilir.

### En ucuz çürütme

Yaklaşık 400 asal için q_p(ℓ) hesaplamak (yaklaşık 80 000 çift) ve korelasyonla χ² testini uygulamak.

- **Kontrol kolu:** Sütun karıştırma (aynı marjinaller korunur).
- **Hakem:** runtime.

### AD6

KS-27 ile KS-33 arasındaki deneylerde ezber tahmin ("asala özgü iz yok") çoğunlukla tuttu. Bu nedenle bu tohum için de en olası sonuç "ilişki yok".

## Elenenler

| Fikir | Gerekçe |
|---|---|
| Satır başına düzgün dağılım testi | Heath-Brown ve Ostafe–Shparlinski bunu zaten çalışmış; yeni bilgi yok |
| q_p(ℓ) = 0 çiftlerini (Wieferich benzeri) aramak | Bourgain–Ford–Konyagin–Shparlinski'nin alanı; ucuz ama yalnızca sayım |

## Çift geçişi

Tek bir tohum var; geçilecek çift yok.

**Özet:** 1 tohum, 1 bahis. Henüz çalıştırılmadı; önce bir KS protokolü yazılmalı.
