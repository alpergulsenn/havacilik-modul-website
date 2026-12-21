# Changelog

Her iş bittiğinde en üste bir satır eklenir. Biçim: `- [görev no] Ne yapıldı (kim)`. Kararlar da buraya yazılır.

## 19 Aralık 2026
- [6.3, 6.4] Yayın günü hazırlığı `yayin-gunu-hazirlik` dalında (main'e birleşmedi, canlıda değil): `NOINDEX=false`, `APP_ID=6847236297` (düğmeler https://apps.apple.com/app/id6847236297, akıllı banner). Derleme geçti. Canlıda `/gizlilik/` (yeni cümle ve 19 Aralık tarihi) ve `/destek/` 200 ve güncel; b15e2d5 zaten yayındaydı. Search Console kontrol listesi `project_status.md` bölüm 9'da (Claude).
- [gizlilik] Gizlilik sayfasına sınav takvimi hatırlatmalarının yerel olduğu cümlesi eklendi, güncelleme tarihi 19 Aralık (Claude).

## 14 Aralık 2026
- [6] `project_status.md` güncellendi: e-posta bağlantıları canlıda test edildi, kalan site işleri bölüm 8'de (Alper, Claude).

## 13 Aralık 2026
- [4.6] Yeni sayfalar: `/kosullar/` (uygulamadaki metinle aynı), `/sifre-sifirla/` ve `/eposta-onaylandi/` (e-postadaki bağlantılar için, aramaya kapalı). Gizlilik sayfasına uygulamanın topladığı diğer bilgiler ve Resend eklendi; "8000+ soru" 7500+ oldu (yayındaki sayı 7557). Şifre sayfasında yalnızca herkese açık Supabase anahtarı var; gizli anahtar depoya girmez. Canlıda uçtan uca test edilmedi (Alper, Claude).

## 22 Aralık 2026
- [2.3, 4.4] 15 modülün sorusu siteye yüklendi (`_ham/sorular/ModulNN.json`, modül başına 10 soru, 150 soru; cevap şıkları ve açıklamalar kontrol edildi). Karar (Alper): çok parçalı modüllerde (1, 3, 4, 5, 6, 7, 11, 13, 15) parçalardan bağımsız tek 10 soruluk test, `/modul-N/` sayfasında; parça sayfaları ve parçaya özel test yok, parçaların konu dağılımı sayfada duruyor. Tek parçalı 6 modülde test eskisi gibi. Betik hazır test dosyasını olduğu gibi kullanıyor (`scripts/sorular.py`), test şemasında `parca` isteğe bağlı. "Sorular konu ağırlığına göre seçildi" ifadeleri (SSS, modül sayfası) kaldırıldı, çünkü hazır testler için doğru değil. Ana sayfadaki örnek soru Modül 14 Parça 1'de kaldı. M9'da iki sorunun (m9-03, m9-04) konu adı boştu, modül adı yazıldı (Claude).

## 22 Aralık 2026
- [2.3, 2.4] Bütün parçaların testi yüklendi: 27 parça, her biri 10 soru (270). Alper her parça için `_ham/sorular/ModulNN_ParcaK.json` verdi (tek parçalı modüllerde `ModulNN.json`); parçaya özel dosya varsa aynı parçayı içeren eski `ModulNN.json` yerine geçer. Karar: her parçaya 10 soruluk test. `scripts/sorular.py` liste biçimli hazır test dosyalarını parça başına olduğu gibi kullanıyor (tam 10 soru), eksik/fazlaysa havuz mantığına ya da uyarıya düşüyor. M14 testi yeni dosyadan geldi. M9'da iki sorunun (m9-03, m9-04) konu adı boştu, modül adı yazıldı. "Sorular konu ağırlığına göre seçildi" ifadeleri SSS ve sayfalardan kaldırıldı (hazır testler için doğru değil). Sorular henüz teknik kontrolden geçmedi (2.4) (Claude).

## 8 Aralık 2026
- [3.1, 4.4] Modül ve parça sayfalarında sorular artık "Denemeyi başlat"a basılana kadar gizli; konu dağılımı hemen altta görünüyor. "Parça testini çöz" ve "Testi tekrar çöz" (`#test`) doğrudan soruyla açılır. Ana sayfadaki örnek soru değişmedi. Edge ile 390 ve 1440 px'te denendi (Alper, Claude).
- [4.1] Üst menü bağlantılarının arasına ince dikey ayraç çizgisi (Alper, Claude).

## 7 Aralık 2026
- [4.1] Üst menü yeniden (Alper): kutulu sekmeler kalktı, açık renk düz yazı; bulunulan bölümün altı mavi çizgili. Mobilde logoyla aynı satırda, "Uygulama" gizli (Claude).
- [4.1] Üst menü: düz yazı bağlantılar çerçeveli sekmelere döndü; üzerine gelince dolu, bulunulan bölüm (Modüller, Rehber) dolu görünüyor. Dar ekranda ikinci satırda üç sekme birden (artık "Uygulama" mobilde de var) (Alper, Claude).
- [2.3] Karar: talimat geçerli (Alper). Site verisi SHT-66 AMC1 Ek-3'e göre düzeltildi: soru sayısı M6 parça 1 (69), M8 (24), M9 (28), M11 parça 3 (31); süre M13 parça 2 (130 dk). Konu dağılımı M1, M5 parça 1, M6 parça 1, M8, M9, M10, M11 parça 3. Düzeltmeler `scripts/sorular.py` içinde, Excel'e dokunulmadı. Modül listesi yazısındaki tablolar güncellendi (Claude).
- [2.5] **Düzeltme:** Yayındaki 90 gün yazısı SHT-66'nın eski metnine dayanıyordu. 25.08.2026 değişikliği (SHGM mevzuat portalı) 30 günlük istisnayı kaldırmış; yazı güncellendi (Claude).
- [2.5, 5.4] Kalan 3 rehber yazısı: sınav nasıl yapılır, B1 ile B2 farkı, bakım lisansı nasıl alınır (hepsi güncel SHT-66). Modül ve parça sayfalarına "Sınavdan önce oku" bağlantıları. Modül listesinin kaynağı güncel metne çevrildi (Claude).
- Açık: `yapi.json` soru/süre sayıları güncel SHT-66 Ek-3 ile 5 yerde farklı: M6 parça 1 (68/69), M8 (20/24), M9 (35/28), M11 parça 3 (27/31), M13 parça 2 süresi (140/130). Alper'in onayı bekleniyor.
- [6.1, 6.2] Yayın kontrolü: 24 sayfa dört genişlikte taşma ve hata yok; SHGM notu her sayfada, yasak ifade yok; canlıda robots.txt, site haritası ve 404 çalışıyor. Durum dosyasının işaretleri güncellendi (Claude).
- [5] SEO düzeltmeleri: `robots.txt`, `/sitemap.xml` (derlemede koleksiyonlardan, ek paket yok), 404 sayfası, yapılandırılmış veri (kuruluş ve site, sayfa yolu, rehber makalesi), uzun modül başlıklarında sıra değişti. `noindex` duruyor; bütün testler hazır olmadan kaldırılmayacak (Alper onayı, Claude).
- [5] `seo-audit` ve `schema` taraması (23 sayfa): robots.txt, site haritası, 404 sayfası ve yapılandırılmış veri yok; Modül 5, 11, 13 başlıkları uzun; testi olmayan modüllerin başlığı "deneme testi" diyor. Başlık tekrarı, kırık ya da sahipsiz sayfa, alt metni eksik görsel yok. Düzeltmeler Alper'in onayını bekliyor (Claude).
- [4.2] Bağlantı önizleme görseli (`public/og.png`) yenilendi: üç seçenekten A, "Modüle hazır mısın?" iş kartı. Eski başlık ve "Ücretsiz deneme" damgası gitti (Alper, Claude).
- [2.5] Rehber: modül listesinden "Ortak ve lisansa özel modüller" paragrafı kaldırıldı, kaynaklara KDM-ORG eklendi. Yeni yazı "Modül sınavında 90 gün bekleme kuralı" (kaynak: SHT-66, 22.09.2025, Ek-3 ve 66.A.25; PDF metninden doğrulandı) (Alper, Claude).
- Karar: sitedeki sorular olduğu gibi (dört şıklı) kalıyor; şık sayısından sitede bahsedilmeyecek (Alper).
- [4.3] Ana sayfa: "Modülünü seç" ve "Daha fazla soru" artık tam ekran modül seçiciyi açıyor (`ModulSecici.astro`, lisans filtreli; masaüstünde 3 sütun). Sayfa yerinde kalıyor; Kapat, Esc ve dışına tıklama kapatıyor (Alper, Claude).

## 6 Aralık 2026
- [4.2] Alt bilgi, iletişim ve destek sayfalarındaki sosyal medya bağlantıları yeni sekmede açılıyor (Alper, Claude).
- [4.1] Büyük harfte "i" → "I" hatası (Alper'in Edge'inde): sayfa Türkçe sayılmayınca oluşuyor; `<html lang>` değiştirilerek birebir üretildi. Düzeltme: `<body lang="tr">` ve `-webkit-locale: 'tr'`; aynı senaryoda İ doğru çıkıyor. Önceki "yazı tipinin noktası küçük" tahmini yanlıştı (Claude).
- [4.1] Ana sayfa (Alper'in isteğiyle): çevirmeli levhalar kaldırıldı, modül numarası ve eki mavi yazıyla kayarak, 1,5 sn'de bir karışık sırayla değişiyor; ekran görüntüleri fareyle büyüyor (mavi çerçeve parlaması yok); alt bilgi ayrı tonda bant; sosyal ikonlar Bootstrap Icons (MIT); örnek sorudaki SHGM notu kaldırıldı (alt bilgide duruyor); lisans filtresinde yana kayma geçişi, sekmelerden sayılar kalktı, bant başlığındaki sayı filtreye göre değişiyor. Bulgu: Alper'in bilgisayarında Windows animasyon efektleri kapalı, bu yüzden masaüstünde hareketler azaltılmış görünüyor. Açık: masaüstünde ü/i noktalarının görünmemesi yeniden üretilemedi, ekran görüntüsü bekleniyor (Claude).
- [4.1, 4.6] "Ücretsiz deneme" damgası kaldırıldı, düğmelerin altına küçük "Uygulama tamamen ücretsiz." notu; örnek sorunun düğmesi "Daha fazla soru" (modül listesine gider); uygulama bölümü başlığı değişti. İletişim sayfası formsuz: e-posta, yazarken ipuçları ve sosyal hesaplar. Karar: form servisi sonraya (Alper, Claude).
- [4.1] Ana sayfa güncellemesi (Alper'in isteğiyle): başlık "Modül N'e hazır mısın?" ve çevirmeli pano (numara ve ek 2 sn'de bir değişir; hareket azaltılmışsa, başlık üstündeyken ve ekran dışındayken durur), kısa uygulama odaklı giriş metni, dikkat kutusu yerine ince italik not, "Uygulamada neler var" yeniden tasarlandı (rakamlar, 6 kısa özellik, koyu vitrin, hover'da öne çıkan ekranlar), alt bilgide sosyal ikonlar ve e-posta yerine İletişim sayfası (`/iletisim/`, form servisi seçilene kadar e-posta uygulamasını açar) (Claude).
- [2.1, 3.1] Deneme testi 15 sorudan 10 soruya indi (Alper): `sorular.py`, şema, sayfa metinleri, SSS, ilerleme çubuğu 10 parça. Geçme notu yüzdeyle hesaplanıyor (%75), yani 10 soruda en az 8 doğru gerekir (Claude).
- [5, 6] web-design-guidelines taraması ve düzeltmeler: odaklanan öğe sabit çubukların arkasında kalmıyor (scroll-padding ve test içi scroll-margin), yatay telefonda çentik boşlukları, kıvrık tırnak, başlıklarda text-wrap, marka adında translate=no, tarihler Intl ile, alt bilgi ve SSS hover (Alper, Claude).
- [4.6] Gizlilik: uygulama içindeki "Hesabı sil" düğmesi eklendi. KDM-ORG kaynakları (SHGM) okundu: dijital eğitim ve sınav platformunun kullanım kılavuzu, modül sınavı kuralı içermiyor; rehber kaynağı SHT-66 olarak kaldı (Alper, Claude).
- [4.6] Gizlilik sayfası (`/gizlilik/`): Apple/Google/e-posta girişi, ad, e-posta, ilerleme, Supabase, KVKK hakları, sitenin çerezsiz olduğu. Üst menüye Rehber, alt bilgiye Rehber ve Gizlilik. Karar: site istatistiği şimdilik eklenmedi (Alper, Claude).
- [2.5] "B1 ve B2 modül listesi" yayına alındı; kaynak SHGM SHT-66 talimatı (Alper onayı, Claude).
- [4.6] Destek başlıkları "Uygulamada sorun varsa", "Soruda hata varsa" (Alper).
- [4.6, 2.6] SSS (`/sss/`, 9 soru) ve destek (`/destek/`: uygulama sorunu ve soru hatası için hazır e-posta şablonları, sosyal hesaplar) sayfaları. Alt bilgiye Modüller, Sık sorulanlar, Destek bağlantıları eklendi (Claude).
- [4.2] Alt bilgiye YouTube bağlantısı eklendi (Alper, Claude).
- [4.5, 2.5] Rehber şablonu: `/rehber/` ve `/rehber/<adres>/` (içindekiler, kaynaklar, son güncelleme, SSS, ilgili modüller, düzeltme e-postası). Taslaklar yalnızca geliştirme sunucusunda. İlk taslak "B1 ve B2 modül listesi" (Claude).
- [3.1] Test ekranı: soru alanı ekranı dolduruyor, soru dikey ortada; açıklama açılınca soru yerinde kalıyor, sığmazsa gerektiği kadar yukarı çıkıyor. İlk cevapta sayfa test ekranına yumuşakça oturuyor. Teste giden bağlantılar `#test` ile açılıyor (Alper, Claude).
- [4.2] Sekme simgesi (favicon) ve iPhone ana ekran simgesi logomuzla değiştirildi, Astro'nun varsayılan simgesi silindi. Alt bilgiye LinkedIn eklendi. "Tamamen ücretsiz" büyütüldü. Şıklar mavi/lacivert kalıyor (Alper, Claude).
- [3.1, 4.2, 4.3] İlerleme çubuğu ve sayaçta doğru sönük yeşil (#2f7a57), yanlış kiremit kırmızısı (#a8423c). Kapanış metni: 300+ konu anlatımı, 8000+ soru (sınav tarzında), gerçek sınavla birebir denemeler, tamamen ücretsiz. "Konu başına 20+ soru" ifadesi kaldırıldı. Alt bilgiye YouTube ve LinkedIn yeri açıldı; bağlantılar `src/site.ts`'e girilince görünecek (Alper, Claude).
- [3.1, 4.4] Karar: Deneme testi iş kartı değil, sade sınav ekranı (Alper, mobil denemeden sonra). Numara ve imza sütunu kaldırıldı, yazılar küçüldü, konu açıklamaya taşındı. Üstte sabit sayaç ve ilerleme çubuğu, altta sabit "Sıradaki soru"; soru telefonda tek ekrana sığıyor. Ana sayfadaki örnek soru metni güncellendi (Claude).
- [3.1-3.5, 4.4] Test bileşeni ve modül sayfaları: `/modul-N/` (15 sayfa) ve `/modul-N/parca-K/`, `TestKarti` (tek tek sorular, 15 hücrelik imza şeridi, sonuç ekranı, paylaş, tekrar çöz), `KonuDagilimi` tablosu, "Bu soruda hata var" e-postası. Şıklar radyodan düğmeye çevrildi. Global "hareketi sıfırla" kuralı kaldırıldı, her bileşen kendi azaltılmış hareketini taşıyor. Edge ile uçtan uca denendi, JS hatası yok (Claude).
- [4.3] Uygulama özellikleri Alper'in verdiği bilgiyle güncellendi: 300+ konu, konu başına 20+ soru, toplam 8000+ soru, konu dağılımı bilgisi, denemeler gerçek sınavla birebir (konu dağılımı, soru sayısı, süre). Ana sayfa commit edilip yayına alındı (Alper, Claude).
- [4.3, 4.7] Ana sayfa gözden geçirmesi sonrası düzeltmeler: mobil sabit çubukta "Modülünü seç" + "App Store", kartın içinde DİKKAT kutusu (deneme sorusu / SHGM notu), konu etiketi sorunun altına alındı, cevaplanan şıklar daha okunur, ekran görüntüleri masaüstünde kaydırmasız. Doğrulanmamış "300+ konu" ve "20+ soru" ifadeleri çıkarıldı. Genel paylaşım görseli `public/og.png` eklendi. Mobil sabit çubuk, sayfadaki asıl düğmeler ekrandayken gizleniyor; aynı eylem iki kez görünmüyor. Gözden geçirmedeki bütün maddeler kapandı (Claude).

## 5 Aralık 2026
- [4.1-4.3, 3.1] Ana sayfa ve ortak düzen yapıldı (Bakım İş Kartı): kendi sunucumuzdan fontlar, B1/B2 filtreli modül listesi, Modül 14 Parça 1'den canlı örnek soru adımı, uygulama ekranları. impeccable denetimi temiz (Claude).
- [0.8, 2.1, 2.3] Modül listesi Excel'den alındı (15 modül, 27 parça). Karar: B2 12 modül, test parça başına, ham veri depo dışında (Alper). `_ham/` (gitignore), `scripts/sorular.py` (`npm run sorular`), yeni şema (`moduller` + `testler`), örnek test Modül 14 Parça 1. Logo `src/assets/logo.png`, uygun ekran görüntüleri `src/assets/uygulama/`. Derleme başarılı (Claude).
- [0.9] Karar: Tasarım yönü "Bakım İş Kartı" (Alper). Yön sözleşmesi `.impeccable/surfaces/` altına yazıldı (Claude).
- [0.9] impeccable init: `PRODUCT.md` yazıldı. Telemetri açık bırakıldı. Tasarım yönü için 3 seçenek ve taslakları sunuldu (Alper, Claude).
- [0.10] Onayla kuruldu: impeccable, emilkowalski/skills (21 skill), seo-audit, schema. impeccable'ın Codex kopyası Claude Code kopyasıyla değiştirildi. Snyk uyarısı incelendi: raporlar yalnızca `impeccable login` yapılırsa yükleniyor; login yapılmayacak (Alper, Claude).
- [0.10] Skill repoları kurmadan önce incelendi. web-design-guidelines kuruldu (`.claude/skills/`, `skills-lock.json`). impeccable binary indirdiği için onaya sunuldu. seo-audit kaynağı coreyhaines31/marketingskills olarak bulundu (Claude).
- [0.7, 6.3b] destek@havacilikmodul.com test edildi: Resend alıyor, Gmail'e yönlendiriyor (Alper).
- [0.7] E-posta servisi Resend. Gelen e-postalar Resend paneline düşüyor, Gmail yönlendirmesi görev 6.3b olarak eklendi (Claude).
- [0.4] Karar: 5 rehber yazısı listesi onaylandı (Alper).
- [0.7] Destek adresi destek@havacilikmodul.com olacak, kurulumu e-posta servisine bağlı (Alper).
- [1.4] HTTPS sertifikası çıktı. https://havacilikmodul.com yayında, http ve www yönlendiriliyor. Faz 1 tamamlandı (Alper, Claude).
- [2.1-2.2] İçerik şemaları eklendi (`src/content.config.ts`). Soru klasörü `src/data/moduller` oldu. Format README'leri yazıldı. Şema geçerli ve hatalı deneme verisiyle test edildi (Claude).
- [1.4] DNS kayıtları girildi, park sayfası A kaydı silindi. havacilikmodul.com `http` ile açılıyor, HTTPS sertifikası bekleniyor (Alper, Claude).
- [1.1] GitHub Desktop'ın açtığı boş alt depo silindi. Asıl depo Desktop'a eklendi (Alper, Claude).
- [1.3] İlk otomatik yayın başarılı: alpergulsenn.github.io/havacilik-modul-website (Claude).
- [1.3] GitHub deposu bağlandı, GitHub'daki ilk commit birleştirildi. Pages yayın iş akışı (`deploy.yml`) eklendi. `site` adresi havacilikmodul.com olarak ayarlandı. Site yayına kadar `noindex` (Claude).
- [0.6] Alan adı alındı: havacilikmodul.com (Alper).
- [1.3] github.com'da `havacilik-modul-website` deposu açıldı (Alper).
- [1.1] İlk commit atıldı (Claude, Alper onayıyla).
- [1.2] Astro 7 (minimal şablon) kuruldu. `BaseLayout.astro` ve geçici ana sayfa eklendi, derleme başarılı (Claude).
- [1.1] Git deposu açıldı (`main`). Klasör yapısı: `src/layouts`, `src/components`, `src/data/questions`, `src/content/rehber`. README Türkçeleştirildi. `CLAUDE.md`'ye çalışma kuralları yazıldı. Commit henüz atılmadı (Claude).

## 4 Aralık 2026
- [0.2] Karar: Teknoloji Astro (Alper).
- [0.3] Karar: İlk sürümde B1 ve B2 birlikte olacak (Alper).
- [0.8] Modül bilgileri ve sorular uygulamadan alınacak (Alper).
- [0.5] Karar: B1 ve B2'de ortak olan modüller tek sayfa olacak, iki lisansta da ortak olduğu sayfada belirtilecek. URL önerisi `/modul-N/` olarak güncellendi (Alper).
- [0.1] İptal: Ayrı bir web brief'i yok, kaynak Instagram brief'i (bölüm 14). Yanlış anlaşılma düzeltildi (Alper).
- [0] Instagram brief'i analiz edildi. Web sitesi planı `project_status.md` dosyasında fazlara ve görevlere bölündü (Claude).
- [0] `project_status.md` ve `changelog.md` oluşturuldu (Claude).
- [0] Not: Ayrıntılı web brief'i (`claude/havacilik_modul_web_sitesi_brief.md`) klasörde yok. Eklenmesi görev 0.1 olarak açıldı.
