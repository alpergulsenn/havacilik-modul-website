// İçerik koleksiyonları ve şemaları (görev 2.1 ve 2.2).
// Bir dosya şemaya uymazsa derleme hata verir, böylece hatalı veri yayına çıkmaz.
import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const SORU_SAYISI = 15;

const soru = z
	.object({
		// Uygulamadaki soru kimliği. Değişmez; "bu soruda hata var" e-postasında kullanılır.
		id: z.string().min(1),
		soru: z.string().min(1),
		siklar: z.array(z.string().min(1)).min(2).max(5),
		// Doğru şıkkın sırası, 0'dan başlar (0 = A).
		dogru: z.number().int().min(0),
		// Cevaptan sonra gösterilen kısa açıklama.
		aciklama: z.string().min(1),
		// İsteğe bağlı: sorunun ait olduğu konu (uygulamadaki konu adı).
		konu: z.string().optional(),
	})
	.refine((s) => s.dogru < s.siklar.length, {
		message: 'dogru, şık sayısından küçük olmalı',
		path: ['dogru'],
	});

// Her modül bir dosya: src/data/moduller/modul-7.json → adres /modul-7/
// B1 ve B2'de ortak modüller tek dosyadır, lisanslar alanında ikisi de yazılır.
const moduller = defineCollection({
	loader: glob({ pattern: '*.json', base: './src/data/moduller' }),
	schema: z
		.object({
			// Modül numarası, metin olarak ("7", "11A" gibi).
			numara: z.string().min(1),
			ad: z.string().min(1),
			lisanslar: z.array(z.enum(['B1', 'B2'])).min(1),
			// Arama sonucunda görünen açıklama (meta description), en fazla ~160 karakter.
			aciklama: z.string().min(1).max(170),
			// Sayfada sıralama için. Verilmezse numaraya göre sıralanır.
			sira: z.number().int().optional(),
			sorular: z.array(soru).length(SORU_SAYISI),
		})
		.refine((m) => new Set(m.sorular.map((s) => s.id)).size === m.sorular.length, {
			message: 'Aynı modülde iki soru aynı id ile olamaz',
			path: ['sorular'],
		}),
});

// Rehber yazıları: src/content/rehber/<adres>.md → /rehber/<adres>/
const rehber = defineCollection({
	loader: glob({ pattern: ['**/*.md', '!**/README.md'], base: './src/content/rehber' }),
	schema: z.object({
		baslik: z.string().min(1),
		aciklama: z.string().min(1).max(170),
		yayin: z.coerce.date(),
		// Her içerik kontrolünde güncellenir; sayfada "Son güncelleme" olarak görünür.
		guncelleme: z.coerce.date(),
		// En az bir resmi kaynak zorunlu (SHGM mevzuatı, duyuru vb.).
		kaynaklar: z
			.array(z.object({ ad: z.string().min(1), url: z.url().optional() }))
			.min(1),
		// İç linkleme için ilgili modüllerin dosya adları ("modul-7" gibi).
		ilgiliModuller: z.array(z.string()).default([]),
		// İsteğe bağlı SSS; FAQPage yapılandırılmış verisine dönüşür.
		sss: z.array(z.object({ soru: z.string().min(1), cevap: z.string().min(1) })).default([]),
		// true ise yayınlanmaz.
		taslak: z.boolean().default(false),
	}),
});

export const collections = { moduller, rehber };
