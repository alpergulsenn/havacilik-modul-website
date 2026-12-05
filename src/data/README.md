# Site verisi

Bu klasördeki dosyalar **elle düzenlenmez**. `npm run sorular` komutu ham veriden üretir.

## Ham veri (`_ham/`, depoya girmez)

Depo herkese açık olduğu için soru bankası ve uygulama dosyaları `_ham/` klasöründe durur. Bu klasör `.gitignore`'da.

| Dosya | Ne |
| --- | --- |
| `_ham/soru-sablonu.xlsx` | Uygulamanın soru şablonu. Site yalnızca Modüller, Denemeler ve Konular sayfalarını okur. |
| `_ham/sorular/**/*.json` | Uygulamanın konu başına soru dosyaları. Olduğu gibi atılır, alt klasör serbest. |
| `_ham/ekranlar/` | Uygulama ekran görüntülerinin aslı. Sitede kullanılanlar `src/assets/uygulama/` altında. |

Yeni soru eklemek: JSON'u `_ham/sorular/` içine at, `npm run sorular` çalıştır, değişen `src/data/` dosyalarını commit et.

## Üretilen dosyalar

- `yapi.json`: modüller, lisanslar (B1/B2), parçalar, sınav süreleri, konular ve sınavdaki soru sayıları.
- `testler/modul-N-parca-K.json`: parça başına 15 deneme sorusu. Bir parçada 15'ten az uygun soru varsa test üretilmez.

Seçim kuralları (`scripts/sorular.py`):
- 15 soru, konulara sınavdaki ağırlıklarına göre dağıtılır.
- Seçim sabittir: aynı ham dosyalar her seferinde aynı soruları verir.
- Kör çözümde (`kor_cevap`) farklı cevap çıkan sorular atlanır.
- Uygulamanın iç alanları (model, kaynak, zorluk vb.) siteye yazılmaz.
- Lisans dağılımı Excel'de olmadığı için betikte tanımlı: B1 13 modül, B2 12 modül, 1-10 ortak.

Şema `src/content.config.ts` dosyasındadır; kurala uymayan dosya derlemeyi durdurur.

Hatırlatma: Sorular "deneme sorusu"dur. "Çıkmış soru" ya da "gerçek SHGM sorusu" ifadesi geçmez.
