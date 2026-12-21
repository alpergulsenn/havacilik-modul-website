# Havacılık Modül Web Sitesi: Proje Durumu

> **Bu dosya projenin tek kaynağıdır.** Her oturumda önce bu dosya ve `changelog.md` okunur, bütün proje okunmaz.
> Görev bitince: durum işareti güncellenir, `changelog.md`'ye bir satır eklenir. Alper de düzenleyebilir.
> Son güncelleme: 19 Aralık 2026 (uygulama incelemeye gönderildi; yayın günü değişiklikleri `yayin-gunu-hazirlik` dalında hazır, main'e birleşmedi: bölüm 8)

**Durum işaretleri:** `[ ]` yapılmadı · `[~]` devam ediyor · `[x]` bitti · `[?]` karar/onay bekliyor · `[-]` iptal/ertelendi

---

## 1. Özet (değişmeyen kararlar)

| Konu | Karar |
| --- | --- |
| Ad | Havacılık Modül (kesin) |
| Amaç | SEO: "modül 14 soruları", "modül 13 sınavı kaç soru" gibi aramalardan gelen kişi deneme testi çözer, uygulamayı indirir |
| Uygulama | SHGM KDM modül sınavlarına hazırlık. B1: 13 modül, B2: 12 modül (1-10 ortak; yalnız B1: 11, 15, 17; yalnız B2: 13, 14). Toplam 15 modül, 27 sınav parçası. Önce App Store |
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
| Modül test sayfası (her modüle bir sayfa, ortak modüller tek sayfa) | 10 soruluk deneme testi; doğru/yanlış açıklamalı. Sonunda "yanlışlarını uygulamada çalış" çağrısı, sonucu paylaş butonu. Her soruda "bu soruda hata var" (e-posta) bağlantısı |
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
- [x] 0.7 Destek e-postası: **destek@havacilikmodul.com**. Resend üzerinden alınıyor ve Gmail'e yönlendiriliyor, test edildi. **DNS'teki e-posta kayıtlarına (MX: receive-euw1.forge.rmta.net) dokunulmaz.**
- [x] 0.8 Modül listesi: uygulamanın soru şablonundan (`_ham/soru-sablonu.xlsx`) alındı. 15 modül, 27 parça; lisans dağılımı Alper onaylı (5 Aralık 2026).
- [x] 0.9 Tasarım yönü (5 Aralık 2026): **Bakım İş Kartı** seçildi. Test bir iş kartı; her soru bir adım, doğru cevap mavi TAMAM damgası. Açık mavi kâğıt kart (#E9F0F5) koyu lacivert çerçevede, lacivert mürekkep, turuncu yalnızca DİKKAT kutusunda. Fontlar Archivo Narrow, Archivo, Courier Prime. Ürün bilgisi `PRODUCT.md`, yön sözleşmesi `.impeccable/surfaces/src-pages-index-astro.md`, seçilen taslak `.impeccable/mocks/decision/model-pick.html`. Risk: 'devlet dairesi formu' havasına kaymamalı.
- [x] 0.10 Skill kurulumu (5 Aralık 2026). Hepsi `.claude/skills/` altında, kaynak ve commit `skills-lock.json`'da. Sıra: kur → tasarım yönü seçenekleri → onay → inşa → web-design-guidelines taraması → seo-audit. Kurulmayanlar: taste-skill, canvas-design.
  - web-design-guidelines (vercel-labs/agent-skills): site bitince kontrol için. Hosting GitHub Pages, Vercel ayarı eklenmez.
  - impeccable (pbakaus/impeccable): ana tasarım skill'i. Kurucu Codex kopyasını (`.agents/`) getirdi; Claude Code kopyasıyla (`.claude/`, aynı commit) değiştirildi. `npx skills update` bunu geri bozabilir, güncellemeden sonra kontrol edilmeli. İlk çalıştırmada GitHub'dan bir program indirir (SHA-256 ile doğrulanır). **Kurallar:** `npx impeccable login` yapılmaz (critique/audit raporları hesaba yüklenir, girişsiz yerelde kalır). Hook (`/impeccable hooks on`) yalnızca Alper isterse açılır.
  - emilkowalski/skills: 21 skill kuruldu. Yalnızca modül test bileşeninde kullanılır (animate, review-animations, emil-design-eng vb.), sitenin geri kalanına uygulanmaz.
  - seo-audit + schema (coreyhaines31/marketingskills): yayından önce kullanılır. Not: Google artık FAQ için zengin sonuç göstermiyor (schema skill'i).

### Faz 1: Altyapı (tamamlandı)
- [x] 1.1 Git deposu (`main` dalı), `.gitignore`, `.gitattributes`, klasör yapısı (README'de). İlk commit atıldı.
- [x] 1.2 Astro 7 kuruldu, iskelet derleniyor (`npm run build`). `BaseLayout` sayfası tasarımsız: `lang="tr"` ve SHGM notu var.
- [x] 1.3 GitHub Actions ile GitHub Pages'e otomatik yayın. Depo: github.com/alpergulsenn/havacilik-modul-website. `.github/workflows/deploy.yml` her `main` push'unda derleyip yayınlar. İlk çalıştırma başarılı, geçici adres alpergulsenn.github.io/havacilik-modul-website açılıyor. Site şimdilik `noindex` (BaseLayout'ta `NOINDEX`, yayın günü false yapılacak).
- [x] 1.4 Özel alan adı: **havacilikmodul.com** (turkticaret.net). DNS: 4 A kaydı (185.199.108-111.153) ve `www` CNAME → alpergulsenn.github.io. Panelde AAAA yok. MX (receive-euw1.forge.rmta.net) e-posta için, dokunulmaz. HTTPS sertifikası çıktı (Let's Encrypt, otomatik yenilenir). `http` ve `www` adresleri https://havacilikmodul.com'a yönleniyor.

### Faz 2: İçerik ve veri modeli
- [x] 2.1 Veri şeması (5 Aralık 2026'da yenilendi): `moduller` (`src/data/yapi.json`: modül, lisans, parça, süre, konu, sınavdaki soru sayısı) ve `testler` (`src/data/testler/modul-N-parca-K.json`, parça başına tam 10 soru). İkisi de `npm run sorular` ile ham veriden üretilir, elle düzenlenmez. Format: `src/data/README.md`.
- [x] 2.2 Rehber şeması (`rehber` koleksiyonu): başlık, açıklama, yayın/güncelleme tarihi, en az 1 kaynak (zorunlu), ilgili modüller, SSS, taslak. Format: `src/content/rehber/README.md`.
- [x] 2.3 Soruları aktar. **22 Aralık:** 27 parçanın hepsi yüklü (parça başına 10 soru). Eski not: **Ham veri depoya girmez** (depo herkese açık): Excel ve uygulama JSON'ları `_ham/` (gitignore). Alper JSON'ları olduğu gibi `_ham/sorular/`'a atar, `npm run sorular` parça başına 10 soru seçer (konu ağırlığına göre, kör çözümde tutmayanlar atlanır, iç alanlar yazılmaz). Şu an yalnızca örnek: Modül 14 Parça 1 (120 sorudan 10). Gerçek sorular bekleniyor.
- [ ] 2.4 Soruların teknik kontrolü (Alper ve teknik destek)
- [x] 2.5 Rehber yazıları: beş yazı da yazıldı (modül listesi, 90 gün, sınav nasıl yapılır, B1/B2 farkı, lisans nasıl alınır). Kaynak güncel SHT-66 (25.08.2026 değişikliği, `SHT-66T2026.pdf`); eski `sektorel/talimatlar/SHT-66.pdf` kullanılmaz. Hepsi yayında (90 gün düzeltmesi dahil). Karar: sorular dört şıklı kalıyor, şık sayısından bahsedilmeyecek.
- [~] 2.6 SSS metinleri: ilk 9 soru, yalnızca doğrulanmış bilgiler (`src/data/sss.ts`).
- [x] 2.7 Gizlilik ve destek metinleri

### Faz 3: Test motoru (yalnızca istemci tarafında, veri saklamaz)
- [x] 3.1 Soru gösterimi, cevap seçimi, doğru/yanlış ve açıklama (`SoruAdimi.astro`). Şıklar düğme oldu (ok tuşları artık yanlışlıkla cevaplamıyor). Sade sınav ekranı (Alper'in kararı, 6 Aralık): sabit sayaç ve ilerleme çubuğu, sabit "Sıradaki soru". Animasyonlar emilkowalski `animate` kurallarıyla: doğru/yanlış işareti 160 ms, açıklama 180 ms, soru geçişi 200 ms; hareket azaltmada yalnızca belirme.
- [x] 3.2 Sonuç ekranı (`TestKarti.astro`): puan, yüzde, %75 eşiği, GEÇTİ/KALDI damgası, yanlış yapılan konular, uygulama çağrısı, tekrar çöz.
- [x] 3.3 Sonucu paylaş: Web Share API, yoksa panoya kopyalama.
- [x] 3.4 "Bu soruda hata var": açıklama kutusunda, soru kimliği ve yeri dolu `mailto:`.
- [~] 3.5 Erişilebilirlik: klavyeyle cevap ve ilerleme, ekran okuyucu duyurusu, adım değişince odak soruya. web-design-guidelines taramasında tekrar bakılacak.

### Faz 4: Ön yüz (skiller yüklendikten ve 0.9 kararlaştırıldıktan sonra)
- [~] 4.1 Tasarım sistemi: `src/styles/global.css` (renkler, kendi sunucumuzdan fontlar `public/fonts/`, düğmeler, bant, etiket). DESIGN.md site bitince yazılacak.
- [x] 4.2 Ortak düzen (`BaseLayout.astro`): üst menü, alt bilgi ve SHGM notu, mobilde sabit indirme çubuğu, Open Graph etiketleri, canonical, App ID gelince akıllı banner. Sabitler `src/site.ts`.
- [~] 4.3 Ana sayfa yapıldı (`src/pages/index.astro`): kart başlığı, başlık, B1/B2 filtreli modül listesi, örnek soru adımı, uygulama özellikleri ve ekranlar, kapanış. impeccable gözden geçirmesindeki düzeltmeler yapıldı (mobil sabit çubuk iki eylem, DİKKAT kutusu, şık okunurluğu, ekranlar masaüstünde ızgara). Uygulama özellik rakamları Alper onayıyla eklendi (300+ konu, konu başına 20+ soru, 8000+ soru, birebir konu dağılımı).
- [x] 4.4 Modül sayfası `/modul-N/` (kart başı, test ya da parça listesi, konu dağılımı tablosu) ve parça test sayfası `/modul-N/parca-K/` (yalnızca testi hazır parçalar). Testi olmayan parçada "hazırlanıyor". Sorular "Denemeyi başlat"a basılınca açılır; `#test` ile gelinirse doğrudan başlar (8 Aralık).
- [x] 4.5 Rehber şablonu: `/rehber/` listesi ve `/rehber/<adres>/` yazı sayfası (içindekiler, kaynaklar, son güncelleme, SSS, ilgili modüller). Taslaklar (`taslak: true`) yalnızca geliştirme sunucusunda görünür.
- [x] 4.6 SSS (`/sss/`), destek (`/destek/`) ve gizlilik (`/gizlilik/`, App Store gizlilik bağlantısı) sayfaları. Gizlilik: giriş Apple/Google/e-posta; ad, e-posta, ilerleme; Supabase. Site istatistiği yok; eklenirse gizlilik sayfası güncellenir. Üst menüye ve alt bilgiye Rehber, alt bilgiye Gizlilik eklendi.
- [~] 4.7 Open Graph görselleri. Genel görsel `public/og.png` (1200×630) hazır; modül başına görseller sonra.

### Faz 5: Teknik SEO
- [x] 5.1 Sayfa başına başlık, açıklama ve canonical
- [x] 5.2 `sitemap.xml` ve `robots.txt`
- [~] 5.3 Yapılandırılmış veri: Organization, MobileApplication, FAQPage, Article, BreadcrumbList (Quiz şeması değerlendirilecek)
- [x] 5.4 İç linkleme: test, ilgili rehber ve ilgili modüller birbirine bağlanır
- [ ] 5.5 App Store akıllı banner'ı (`apple-itunes-app` meta etiketi, uygulama kimliği gerekir)
- [ ] 5.6 Performans: Lighthouse ölçümü, görsel optimizasyonu

### Faz 6: Kontrol ve yayın (uygulama yayına girince)
- [~] 6.1 Mobil ve masaüstü test, kırık link kontrolü
- [x] 6.2 İçerik kuralları kontrolü ("çıkmış soru" geçmiyor, SHGM notu var, garanti vaadi yok)
- [ ] 6.3 App Store linki ve uygulama kimliğini ekle
- [x] 6.3b destek@ e-postaları Gmail'e yönlendiriliyor (Resend, test edildi).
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
- **Karar (5 Aralık 2026): Test parça başınadır.** Öneri: tek parçalı modülde test `/modul-N/` sayfasında; çok parçalı modülde `/modul-N/` parçaları listeler, testler `/modul-N/parca-K/` adresinde.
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
- Ekran görüntüleri: profil ve ana ekranda kişisel bilgi (ad, e-posta), hakkında ekranında eski ad "Modül Hazırlık" var; bu üçü sitede kullanılmaz. Kullanılabilenler `src/assets/uygulama/`. Uygulamadaki eski ad düzeltilmeli mi, Alper'e bırakıldı.
- Sınav kuralları (soru sayısı, süre) değişebilir. Rehberlerde tarih ve kaynak zorunlu.

## 7. Sıradaki adım
- **Durum (7 Aralık 2026):** Site https://havacilikmodul.com adresinde yayında, `noindex`. Ana sayfa (tam ekran modül seçiciyle), modül sayfaları, test, 5 rehber yazısı, SSS, destek, gizlilik, iletişim ve 404 hazır. Arama motoru hazırlığı (robots.txt, site haritası, yapılandırılmış veri) yayında. Alper sayfalarda başka değişiklik istemiyor.
- **Kontrol edildi (7 Aralık):** 24 sayfa 320, 390, 768 ve 1440 px'te yatay taşma, JS hatası ve kırık görsel yok; iç bağlantılar sağlam; her sayfada SHGM notu var, "çıkmış soru" ve garanti vaadi yok.
- **Alper'den beklenen:** (1) Diğer modüllerin soruları: `_ham/sorular/` altına JSON, sonra `npm run sorular` (2.3, 2.4). (2) Uygulama App Store'a girince uygulama kimliği (5.5, 6.3; Apple'ın resmi rozeti de o zaman). (3) Telefonda gözle son kontrol (6.1). (4) 6.5: Instagram ve LinkedIn'e site linki.
- **Yayın günü:** `NOINDEX=false` (bütün testler hazır olunca), Search Console'a ekle, site haritasını gönder (6.4), hız ölçümü (5.6).
- **Veri:** Soru sayıları, süreler ve konu dağılımları güncel SHT-66 Ek-3 ile aynı. Excel'den ayrışan yerler `scripts/sorular.py` içindeki `TALIMAT_*` tablolarında.
- **Açık:** M9 ve M10 konu listeleri talimattaki başlıklara göre; uygulamanın konu kodlarıyla eşleşmiyor. Uygulama da güncellenecekse Excel güncellenip tablolar silinir. Talimatın Modül 2 tablosunda 2.4 Optik satırı yok (toplam 52 için 5 soru); sitede duruyor.
- **Claude, istenirse:** modül başına önizleme görseli (4.7), DESIGN.md.
- App Store düğmesi şimdilik `/#uygulama`'ya gidiyor (App ID yok). Karar: seçicide "Test hazır" etiketi yok; sorular dört şıklı, şık sayısından bahsedilmiyor; form servisi sonraya.

## 8. Güncel durum ve kalan site işleri (14 Aralık 2026)

**Yapıldı (tekrar açılmaz):**
- [x] Kullanım koşulları (`/kosullar/`), güncellenmiş gizlilik, şifre sıfırlama (`/sifre-sifirla/`) ve e-posta onayı (`/eposta-onaylandi/`) sayfaları yayında.
- [x] Uygulamanın kayıt onayı ve şifre sıfırlama e-postaları bu sayfalara geliyor; canlıda test edildi.

**Kalan (yayın günü):**
- [ ] App Store bağlantısı, uygulama kimliği ve akıllı banner (5.5, 6.3).
- [ ] `NOINDEX=false`, Search Console, site haritası (6.4).
- [ ] Telefonda son kontrol (6.1) ve hız ölçümü (5.6).
- [ ] Instagram ve LinkedIn'e site linki (6.5, Alper).
- [ ] Deneme sorularının durumu (2.3, 2.4) yayından önce kontrol edilecek.

## 9. Yayın günü hazırlığı (19 Aralık 2026)

**Durum:** Uygulama 19 Aralık'ta App Store incelemesine gönderildi (onay bekleniyor, yayın elle). Gizlilik (`/gizlilik/`, sınav takvimi cümlesi, 19 Aralık tarihi) ve destek (`/destek/`) sayfaları canlıda, 200 dönüyor. Bunlar App Store Connect'e girilen adresler.

**Hazır, canlıda DEĞİL:** `yayin-gunu-hazirlik` dalı (main'e birleşmedi, push edilmedi). İki dosya, 3 satır:
- `src/layouts/BaseLayout.astro`: `NOINDEX = false`. `/sifre-sifirla/` ve `/eposta-onaylandi/` (`sade`) ve 404 yine noindex kalır.
- `src/site.ts`: `APP_ID = '6847236297'`. Bu, tüm "App Store'dan indir" düğmelerini (`IndirDugmesi`, 3 yerde) `https://apps.apple.com/app/id6847236297` adresine çevirir ve `apple-itunes-app` akıllı banner'ını ekler. (Önceki taslakta `/tr/` vardı, istenen adres için kaldırıldı.)
- Derleme geçti (30 sayfa).

**Yayın günü adımları (sırayla):**
1. [ ] Onay e-postası gelince ve uygulama App Store'da arama/adresle açılınca Alper söyler.
2. [ ] Dalı main'e birleştir ve push et (Alper onayıyla). `deploy.yml` otomatik yayınlar.
3. [ ] Canlıda kontrol: ana sayfada `<meta name="robots">` yok, düğmeler App Store'a gidiyor, akıllı banner, `/sifre-sifirla/` hâlâ noindex.

**Search Console kontrol listesi (yapılacaklar, yalnızca liste):**
- [ ] search.google.com/search-console'da mülk ekle: "Alan adı" türü (havacilikmodul.com) ya da URL öneki https://havacilikmodul.com/
- [ ] Sahipliği doğrula (alan adı mülkü: turkticaret.net DNS'ine TXT kaydı; MX ve e-posta kayıtlarına dokunulmaz)
- [ ] Sitemap gönder: `https://havacilikmodul.com/sitemap.xml` (şu an 27 adres)
- [ ] Ana sayfa ve `/gizlilik/` için URL Denetimi → "Dizine eklenmesini iste"
- [ ] Birkaç gün sonra: Sayfalar raporunda "noindex" ya da "Taranamadı" hatası var mı
- [ ] Core Web Vitals ve Mobil kullanılabilirlik raporlarını kontrol et
- [ ] Bing Webmaster Tools'a mülkü ekle (isteğe bağlı; Search Console'dan içe aktarılabilir)
- [ ] Zaten açık olan: robots.txt `Allow: /` ve sitemap bağlantısı doğru
- [ ] Yayından sonra: Instagram bio ve LinkedIn'e site linki (6.5, Alper), hız ölçümü (5.6)

**Not:** Eski durum notu "bütün testler hazır olunca NOINDEX=false" diyordu (7 Aralık, Alper kararı); soru durumu (2.3, 2.4) yayın öncesi yine kontrol edilmeli. `MobileApplication` yapılandırılmış verisi (5.3) kodda bulunmadı; `downloadUrl` eklenecekse bu da yayın günü işi.

