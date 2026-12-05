# Rehber yazısı formatı

Her yazı bir Markdown dosyasıdır. Dosya adı adresi belirler: `shgm-modul-sinavi-kac-soru.md` → `/rehber/shgm-modul-sinavi-kac-soru/`.
Şema `src/content.config.ts` dosyasındadır. Bu README derlemede atlanır, yazı olarak yayınlanmaz.

```markdown
---
baslik: SHGM modül sınavı kaç soru, kaç dakika?
aciklama: Arama sonucunda görünecek en fazla ~160 karakterlik açıklama.
yayin: 2026-12-05
guncelleme: 2026-12-05
kaynaklar:
  - ad: SHGM SHY-66 Yönetmeliği
    url: https://...
ilgiliModuller: [modul-7, modul-9]
sss:
  - soru: Geçme notu kaç?
    cevap: ...
taslak: false
---

Yazının metni buraya.
```

| Alan | Kural |
| --- | --- |
| `kaynaklar` | En az bir resmi kaynak zorunlu |
| `guncelleme` | Bilgi her kontrol edildiğinde güncellenir, sayfada "Son güncelleme" olarak görünür |
| `ilgiliModuller` | İsteğe bağlı. Modül dosya adları (iç linkleme) |
| `sss` | İsteğe bağlı. Google'da SSS olarak görünebilir |
| `taslak` | `true` ise yayınlanmaz |
