# Havacılık Modül Web Sitesi

Astro ile yapılmış statik site. GitHub Pages'te yayınlanır.

- Proje durumu ve görevler: [project_status.md](project_status.md)
- Yapılanlar: [changelog.md](changelog.md)

## Klasörler

| Klasör | İçerik |
| --- | --- |
| `src/pages/` | Sayfalar (her dosya bir adres olur) |
| `src/layouts/` | Ortak sayfa iskeleti |
| `src/components/` | Tekrar kullanılan parçalar (test motoru vb.) |
| `src/data/moduller/` | Modül deneme soruları, modül başına bir JSON (format: klasördeki README) |
| `src/content/rehber/` | Rehber yazıları, Markdown (format: klasördeki README) |
| `public/` | Olduğu gibi kopyalanan dosyalar (favicon, görseller) |

## Komutlar

| Komut | İş |
| --- | --- |
| `npm install` | Bağımlılıkları kurar |
| `npm run dev` | Geliştirme sunucusu: `localhost:4321` |
| `npm run build` | Siteyi `dist/` klasörüne derler |
| `npm run preview` | Derlenmiş siteyi yerelde gösterir |
