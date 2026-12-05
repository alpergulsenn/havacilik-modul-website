# Havacılık Modül Web Sitesi: Proje Durumu

> **Bu dosya projenin tek kaynağıdır.** Her oturumda önce bu dosya ve `changelog.md` okunur, bütün proje okunmaz.
> Görev bitince: durum işareti güncellenir, `changelog.md`'ye bir satır eklenir. Alper de düzenleyebilir.
> Son güncelleme: 4 Aralık 2026

**Durum işaretleri:** `[ ]` yapılmadı · `[~]` devam ediyor · `[x]` bitti · `[?]` karar/onay bekliyor · `[-]` iptal/ertelendi

---

## 1. Özet (değişmeyen kararlar)

| Konu | Karar |
| --- | --- |
| Ad | Havacılık Modül (kesin) |
| Amaç | SEO: "modül 14 soruları", "modül 13 sınavı kaç soru" gibi aramalardan gelen kişi deneme testi çözer, uygulamayı indirir |
| Uygulama | SHGM KDM modül sınavlarına hazırlık. B1: 13 modül, B2: 14 modül. Önce App Store |
| Hosting | GitHub Pages (statik site, sunucu tarafı yok) |
| Veri | Login yok, kullanıcı verisi yok, çerez yok, sınav sonucu saklanmaz |
| Alan adı | havacilikmodul.com (alındı) |
| Yayın zamanı | Uygulama yayına girince. "Yakında" yok; butonlar doğrudan App Store'a gider. Android için "Android sürümü yakında" notu |
| İstatistik | İlk sürümde yok, yalnızca Google Search Console |
| Dil | Türkçe; İngilizce terimler parantez içinde |

**İçerik kuralları:**
- "Çıkmış soru" veya "gerçek SHGM sorusu" denmez, testler "deneme soruları"dır.
- Her sayfada "SHGM ile bağlantısı yoktur" notu bulunur.
- "Kesin geçersin" gibi garanti vaadi verilmez.
- Havayolu logosu ve üretici markası kullanılmaz.
- Rehber bilgileri SHGM'nin resmi kaynaklarından doğrulanır. Her yazıda son güncelleme tarihi ve kaynak bulunur.

**Marka paleti** (Instagram'dan gelir, tasarım aşamasında kesinleşir): zemin #081A2E · kart #0E2A47 · orta mavi #1F4E6B · parlak mavi #3B9AE1 · gri-mavi #9FB8C9 · açık metin #F2F5F7 · turuncu vurgu #FF8A1F (az kullanılır). Logo: mavi gradyan zeminde beyaz kanat ucu (winglet).

---

## 2. Sayfa yapısı (ilk sürüm)

| Sayfa | İçerik |
| --- | --- |
| Ana sayfa | Değer önerisi, B1/B2 modül listesi, "Uygulamada neler var" bölümü, App Store butonu |
| Modül test sayfası (her modüle bir sayfa, ortak modüller tek sayfa) | 15 soruluk deneme testi; doğru/yanlış açıklamalı. Sonunda "yanlışlarını uygulamada çalış" çağrısı, sonucu paylaş butonu. Her soruda "bu soruda hata var" (e-posta) bağlantısı |
| Rehber yazısı | Sınav yapısı (soru sayısı, süre, parça, geçme notu), B1/B2 farkı, 90 gün bekleme vb. |
| SSS | Sık sorulan sorular (FAQ yapılandırılmış verisi) |
| Gizlilik | Veri toplanmadığını açıklar (App Store için de gerekir) |
| Destek | İletişim e-postası (App Store için de gerekir) |

**Tüm sayfalarda:** App Store akıllı banner'ı, mobilde sabit indirme butonu, Open Graph önizlemesi, SHGM notu.

---

## 3. Görevler

### Faz 0: Hazırlık ve kararlar
- [-] 0.1 Ayrı web brief'i yok. Kaynak `havacilik_modul_instagram_brief.md` (bölüm 14). Wireframe'i biz çizeceğiz (Faz 4).
- [x] 0.2 Teknoloji seçimi: **Astro** (onaylandı, 4 Aralık 2026).
- [x] 0.3 İlk sürümün kapsamı: **B1 ve B2 birlikte** (mobil uygulamada da öyle).
- [x] 0.4 İlk rehber yazılarının listesi: bölüm 5'teki 5 yazı onaylandı.
- [~] 0.5 URL yapısı. Ortak modüller kararlaştırıldı (bölüm 5), kalan öneri onay bekliyor.
- [x] 0.6 Alan adı alındı: **havacilikmodul.com** (5 Aralık 2026).
- [~] 0.7 Destek e-postası: **destek@havacilikmodul.com** (site bu adresle kurulur). MX Resend'in gelen e-posta sunucusu (receive-euw1.forge.rmta.net), yani alan adına gelen e-postalar Resend paneline düşer. Alper test e-postasıyla doğrulayacak. **DNS'teki e-posta kayıtlarına dokunulmaz** (uygulama e-postaları).
- [ ] 0.8 Modül adları, numaraları ve hangilerinin ortak olduğu: uygulamadan alınacak (Alper sağlar).
- [?] 0.9 Tasarım yönü: skiller ve pluginler yüklendikten sonra konuşulacak. **Bu tamamlanmadan ön yüz tasarımına başlanmaz.**

### Faz 1: Altyapı (tamamlandı)
- [x] 1.1 Git deposu (`main` dalı), `.gitignore`, `.gitattributes`, klasör yapısı (README'de). İlk commit atıldı.
- [x] 1.2 Astro 7 kuruldu, iskelet derleniyor (`npm run build`). `BaseLayout` sayfası tasarımsız: `lang="tr"` ve SHGM notu var.
- [x] 1.3 GitHub Actions ile GitHub Pages'e otomatik yayın. Depo: github.com/alpergulsenn/havacilik-modul-website. `.github/workflows/deploy.yml` her `main` push'unda derleyip yayınlar. İlk çalıştırma başarılı, geçici adres alpergulsenn.github.io/havacilik-modul-website açılıyor. Site şimdilik `noindex` (BaseLayout'ta `NOINDEX`, yayın günü false yapılacak).
- [x] 1.4 Özel alan adı: **havacilikmodul.com** (turkticaret.net). DNS: 4 A kaydı (185.199.108-111.153) ve `www` CNAME → alpergulsenn.github.io. Panelde AAAA yok. MX (receive-euw1.forge.rmta.net) e-posta için, dokunulmaz. HTTPS sertifikası çıktı (Let's Encrypt, otomatik yenilenir). `http` ve `www` adresleri https://havacilikmodul.com'a yönleniyor.

### Faz 2: İçerik ve veri modeli
- [x] 2.1 Soru veri şeması: `src/content.config.ts` (`moduller` koleksiyonu). Modül başına bir JSON (`src/data/moduller/modul-N.json`) ve tam 15 soru. Şema; doğru şık sırasını, benzersiz soru id'lerini ve açıklama uzunluğunu derlemede kontrol eder. Format: `src/data/moduller/README.md`.
- [x] 2.2 Rehber şeması (`rehber` koleksiyonu): başlık, açıklama, yayın/güncelleme tarihi, en az 1 kaynak (zorunlu), ilgili modüller, SSS, taslak. Format: `src/content/rehber/README.md`.
- [ ] 2.3 Uygulamadan soruları aktar: her modül için 15 soru, ortak modüller tek dosya (Alper soruları sağlar, formata Claude çevirebilir)
- [ ] 2.4 Soruların teknik kontrolü (Alper ve teknik destek)
- [ ] 2.5 Rehber yazılarını yaz; bilgileri SHGM kaynağından doğrula
- [ ] 2.6 SSS metinleri
- [ ] 2.7 Gizlilik ve destek metinleri

### Faz 3: Test motoru (yalnızca istemci tarafında, veri saklamaz)
- [ ] 3.1 Soru gösterimi, cevap seçimi, doğru/yanlış ve açıklama
- [ ] 3.2 Sonuç ekranı: puan, %75 eşiği, "yanlışlarını uygulamada çalış" çağrısı
- [ ] 3.3 Sonucu paylaş (Web Share API, desteklenmiyorsa panoya kopyala)
- [ ] 3.4 "Bu soruda hata var": soru kimliği dolu bir `mailto:` bağlantısı
- [ ] 3.5 Erişilebilirlik: klavyeyle kullanım, ekran okuyucu etiketleri

### Faz 4: Ön yüz (skiller yüklendikten ve 0.9 kararlaştırıldıktan sonra)
- [ ] 4.1 Tasarım sistemi: renk, font, bileşenler
- [ ] 4.2 Ortak düzen: üst menü, alt bilgi, SHGM notu, mobil sabit indirme butonu
- [ ] 4.3 Ana sayfa
- [ ] 4.4 Modül test sayfası şablonu
- [ ] 4.5 Rehber yazısı şablonu
- [ ] 4.6 SSS, gizlilik ve destek sayfaları
- [ ] 4.7 Open Graph görselleri (genel ve modül başına)

### Faz 5: Teknik SEO
- [ ] 5.1 Sayfa başına başlık, açıklama ve canonical
- [ ] 5.2 `sitemap.xml` ve `robots.txt`
- [ ] 5.3 Yapılandırılmış veri: Organization, MobileApplication, FAQPage, Article, BreadcrumbList (Quiz şeması değerlendirilecek)
- [ ] 5.4 İç linkleme: test, ilgili rehber ve ilgili modüller birbirine bağlanır
- [ ] 5.5 App Store akıllı banner'ı (`apple-itunes-app` meta etiketi, uygulama kimliği gerekir)
- [ ] 5.6 Performans: Lighthouse ölçümü, görsel optimizasyonu

### Faz 6: Kontrol ve yayın (uygulama yayına girince)
- [ ] 6.1 Mobil ve masaüstü test, kırık link kontrolü
- [ ] 6.2 İçerik kuralları kontrolü ("çıkmış soru" geçmiyor, SHGM notu var, garanti vaadi yok)
- [ ] 6.3 App Store linki ve uygulama kimliğini ekle
- [ ] 6.3b destek@ e-postalarını Gmail'e yönlendir (Resend yönlendirme özelliği ya da uygulama arka ucunda webhook)
- [ ] 6.4 `NOINDEX` bayrağını kaldır, Search Console'a ekle, sitemap gönder
- [ ] 6.5 Instagram bio'suna ve LinkedIn sayfasına site linkini ekle (Alper)

---

## 4. Teknoloji: Astro seçildi (0.2). Değerlendirilen seçenekler aşağıda.

| Seçenek | Artı | Eksi |
| --- | --- | --- |
| **Astro (öneri)** | Statik çıktı, varsayılan olarak sıfır JS. İçerik koleksiyonları markdown ve JSON için hazır. Test motoru tek bir etkileşimli bileşen (island) olarak çalışır. Sitemap entegrasyonu var. SEO için çok uygun | Yeni bir çatı öğrenmek gerekir (az) |
| Eleventy (11ty) | Çok hafif ve basit | Etkileşimli test için ayrı JS yazmak gerekir, tip desteği zayıf |
| Next.js (statik export) | Büyük ekosistem | GitHub Pages için gereğinden ağır, sayfalara fazla JS yükler |
| Düz HTML + JS | Hiç bağımlılık yok | 27 test sayfası ve rehberleri elle yönetmek zor, tekrar çok |

"Backend" yok: GitHub Pages yalnızca statik dosya sunar. Sorular ve rehber yazıları derleme sırasında sayfalara gömülür. Hata bildirimi `mailto:` ile yapılır.

---

## 5. Öneriler (onay bekliyor)

**URL yapısı (0.5):**
- **Karar (4 Aralık 2026):** B1 ve B2'de ortak olan modüller **tek sayfa** olur. Sayfada iki lisansta da ortak olduğu belirtilir ve SEO buna göre yapılır (başlık ve açıklamada "B1 ve B2"). Yinelenen içerik sorunu böylece ortadan kalkar.
- Öneri: Modül sayfaları lisans klasörü olmadan tek düzeyde durur, ör. `/modul-7/`. Ortak ve lisansa özel modüller aynı yapıyı kullanır. Lisansa özel modüller (B1'e ya da B2'ye özgü) sayfada etiketle gösterilir. `/b1/` ve `/b2/` sayfaları o lisansın modüllerini listeler.
- `/rehber/<konu>/` (ör. `/rehber/shgm-modul-sinavi-kac-soru/`)
- `/sss/`, `/gizlilik/`, `/destek/`

**İlk rehber yazıları (0.4, onaylandı):**
1. SHGM modül sınavı nasıl yapılır? (soru sayısı, süre, geçme notu %75)
2. B1 ile B2 arasındaki fark
3. Sınavda kalınca 90 gün bekleme kuralı
4. B1 ve B2 modül listesi
5. Uçak bakım teknisyeni lisansı nasıl alınır? (yol haritası)

---

## 6. Açık sorular ve riskler
- App Store uygulama kimliği yayından önce gerekiyor (akıllı banner ve linkler için).
- Modül sayısı: Sitede B1'de 13, B2'de 14 modül var ama ortaklar tek sayfa olacağı için toplam test sayfası 27'den az olur. Kesin sayı 0.8'deki modül listesiyle belli olur.
- Sınav kuralları (soru sayısı, süre) değişebilir. Rehberlerde tarih ve kaynak zorunlu.

## 7. Sıradaki adım
- Alper: Tasarım yönü ve skiller (0.9), bir prompt ile anlatılacak.
- Alper: destek@havacilikmodul.com adresine test e-postası at, Resend panelinde görünüyor mu bak (0.7).
- Alper: Uygulamadan modül listesi ve sorular (0.8, 2.3), hangi formatta olursa.
- Claude: Rehber yazılarının taslakları (2.5) tasarımdan bağımsız başlatılabilir. Bilgiler SHGM kaynağından doğrulanır.
