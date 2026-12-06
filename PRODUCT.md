# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

- **Birincil:** Türkiye'de uçak bakım teknisyeni lisansına (B1 mekanik, B2 aviyonik) hazırlanan kişiler: SHMYO ve havacılık lisesi öğrencileri, kurs öğrencileri, lisans sınavına girecek teknisyenler, sektöre girmek isteyen gençler.
- **Geliş durumu:** Çoğunlukla Google aramasından gelirler ("modül 14 soruları", "modül 13 sınavı kaç soru", "SHGM modül sınavı kaç soru"). Bir sorunun cevabını ya da kendini sınamanın bir yolunu ararlar. Siteyi ilk kez görürler, markayı tanımazlar.
- **Yaptıkları iş:** Bir modülün 10 soruluk deneme testini çözüp nerede olduklarını görmek, sınav kuralları hakkında net ve güvenilir bilgi almak; işe yararsa uygulamayı indirmek.

## Product Purpose

Havacılık Modül, SHGM KDM modül sınavlarına hazırlık uygulamasıdır (önce App Store). Site uygulamanın vitrini ve SEO kapısıdır: aramadan gelen kişi küçük bir deneme testi çözer veya bir rehber yazısı okur, değer görür ve uygulamayı indirir.

**Başarı:** Arama sonuçlarında modül ve sınav sorgularında görünmek; test çözen ve rehber okuyan ziyaretçinin App Store'a gitmesi.

## Positioning

Türkçe, B1 ve B2'ye özel, modül modül hazırlanmış deneme soruları ve açıklamaları; sınav kuralları (soru sayısı, süre, %75 geçme notu, 90 gün bekleme) hakkında kaynak ve tarih gösteren rehberler. Site, uygulamadaki içeriğin küçük ve ücretsiz bir tadımıdır.

## Operating Context

- Ziyaretçi büyük olasılıkla telefondadır (arama sonucundan, Instagram bio linkinden).
- Test bir oturuşta çözülür: 10 soru, her cevapta doğru/yanlış ve açıklama, sonunda sonuç, "yanlışlarını uygulamada çalış" çağrısı, sonucu paylaş butonu. Her soruda "bu soruda hata var" e-posta bağlantısı.
- Instagram hesabı (@havacilikmodul) aynı kitleye konuşur ve siteye trafik getirir.

## Capabilities and Constraints

- **Stack:** Astro (statik), GitHub Pages, alan adı havacilikmodul.com. Sunucu tarafı yok.
- **Veri:** Login yok, kullanıcı verisi yok, çerez yok, sınav sonucu saklanmaz. İlk sürümde istatistik yok (yalnızca Search Console).
- **Sayfalar:** Ana sayfa, modül test sayfaları (B1/B2'de ortak modüller tek sayfa, `/modul-N/`), `/b1/` ve `/b2/` listeleri, rehber yazıları (`/rehber/<konu>/`), SSS, gizlilik, destek (destek@havacilikmodul.com).
- **Her sayfada:** App Store akıllı banner'ı, mobilde sabit indirme butonu, Open Graph önizlemesi, "SHGM ile bağlantısı yoktur" notu.
- **Yayın:** Uygulama yayına girince. "Yakında" yok; butonlar doğrudan App Store'a gider. Android için "Android sürümü yakında" notu.
- **Terminoloji:** Türkçe; İngilizce terimler parantez içinde. Testler "deneme soruları"dır.
- **Açık:** Modül adları, numaraları ve hangilerinin ortak olduğu uygulamadan gelecek. App Store uygulama kimliği henüz yok.

## Brand Commitments

- **Ad:** Havacılık Modül (kesin).
- **Logo:** Mavi gradyan zeminde beyaz kanat ucu (winglet).
- **Renk kimliği:** Mavi ana renktir; turuncu yalnızca çok küçük vurgu. "Devlet dairesi" havası istenmiyor. (Ayrıntılı palet tasarım yönünde kesinleşir.)
- **Ses:** Rehber ve test sayfaları ciddi, net ve güven veren; ana sayfa daha canlı ve genç. Instagram'daki "eğlenceli ama her seferinde bir şey öğreten" kişilik sitede ölçülü kullanılır.
- **Yasaklar:** "Çıkmış soru" ve "gerçek SHGM sorusu" denmez. "Kesin geçersin" gibi garanti verilmez. Havayolu logosu ve üretici markası kullanılmaz. SHGM ile bağlantı ima edilmez.

## Evidence on Hand

- Logo dosyası (SVG/PNG), uygulama ekran görüntüleri, Instagram görselleri (3D render ve fotogerçekçi makro): Alper'de var, proje klasörüne eklenecek.
- Sorular: uygulamadan gelecek (modül başına 15, şema `src/content.config.ts`).
- **Yok, uydurulmaz:** Kullanıcı yorumları, indirme sayıları, başarı oranları, puanlar. Uygulama yayında değil.

## Product Principles

1. **Önce değer, sonra indirme.** Ziyaretçi aradığı şeyi (test, bilgi) bedava ve hemen alır; uygulama çağrısı bunun ardından gelir.
2. **Güven doğruluktan gelir.** Rehberlerde kaynak ve tarih; testte açıklama; abartı, garanti ve resmîlik iması yok.
3. **Telefonda bir oturuşta.** Test ve rehber, arama sonucundan gelen biri için hızlı açılır ve tek elle rahat kullanılır.
4. **Mavi, genç, ama devlet dairesi değil.** Ciddi bilgi, canlı bir kimlikle.

## Accessibility & Inclusion

- Türkçe karakterleri tam destekleyen fontlar.
- Test etkileşimlerinde `prefers-reduced-motion` desteği; doğru/yanlış yalnızca renkle değil, ikon ve metinle de belirtilir.
- WCAG AA kontrast hedefi.
