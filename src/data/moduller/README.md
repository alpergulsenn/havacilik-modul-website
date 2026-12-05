# Modül dosyası formatı

Her modül bir JSON dosyasıdır. Dosya adı sayfa adresini belirler: `modul-7.json` → `havacilikmodul.com/modul-7/`.
B1 ve B2'de ortak olan modül **tek dosyadır**, `lisanslar` alanına ikisi de yazılır.
Şema `src/content.config.ts` dosyasındadır. Kurala uymayan dosya derlemeyi durdurur.

```json
{
  "numara": "7",
  "ad": "Bakım Uygulamaları",
  "lisanslar": ["B1", "B2"],
  "aciklama": "Arama sonucunda görünecek en fazla ~160 karakterlik açıklama.",
  "sorular": [
    {
      "id": "uygulamadaki-soru-kimligi",
      "soru": "Soru metni?",
      "siklar": ["A şıkkı", "B şıkkı", "C şıkkı"],
      "dogru": 1,
      "aciklama": "Doğru cevabın kısa açıklaması.",
      "konu": "İsteğe bağlı konu adı"
    }
  ]
}
```

| Alan | Kural |
| --- | --- |
| `numara` | Metin: `"7"`, `"11A"` |
| `lisanslar` | `["B1"]`, `["B2"]` veya `["B1", "B2"]` |
| `aciklama` | En fazla 170 karakter |
| `sira` | İsteğe bağlı. Listede sıralama için tam sayı |
| `sorular` | Tam olarak 15 soru. `id`'ler modül içinde benzersiz |
| `siklar` | 2 ile 5 arası şık |
| `dogru` | Doğru şıkkın sırası, 0'dan başlar (0 = A, 1 = B, 2 = C) |
| `konu` | İsteğe bağlı |

Hatırlatma: Sorular "deneme sorusu"dur. "Çıkmış soru" ya da "gerçek SHGM sorusu" ifadesi geçmez.
