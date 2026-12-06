// İçerik koleksiyonları ve şemaları (görev 2.1 ve 2.2).
// Bir dosya şemaya uymazsa derleme hata verir, böylece hatalı veri yayına çıkmaz.
import { defineCollection } from 'astro:content';
import { file, glob } from 'astro/loaders';
import { z } from 'astro/zod';

// Bu iki koleksiyonun dosyaları elle düzenlenmez: `npm run sorular` ham veriden (_ham/) üretir.
// Ayrıntı: src/data/README.md

const SORU_SAYISI = 10;

const konu = z.object({
	kod: z.string().min(1),
	bolum: z.string().min(1),
	ad: z.string().min(1),
	// SHGM sınavında bu konudan gelen soru sayısı (Excel'deki Konular sayfası).
	soru: z.number().int().min(0),
});

// Modül yapısı: src/data/yapi.json. Sayfa adresi id'den gelir (modul-14 → /modul-14/).
const moduller = defineCollection({
	loader: file('src/data/yapi.json'),
	schema: z.object({
		numara: z.string().min(1),
		ad: z.string().min(1),
		lisanslar: z.array(z.enum(['B1', 'B2'])).min(1),
		parcalar: z
			.array(
				z.object({
					no: z.number().int().min(1),
					ad: z.string().min(1),
					// Parça sınavının süresi (dakika). Boşsa bilinmiyor.
					sure: z.number().int().positive().nullable(),
					// Sınavdaki toplam soru sayısı (konuların toplamı).
					soruSayisi: z.number().int().min(0),
					konular: z.array(konu),
				}),
			)
			.min(1),
	}),
});

const soru = z
	.object({
		// Soru metninden türetilen sabit kimlik; "bu soruda hata var" e-postasında kullanılır.
		id: z.string().min(1),
		soru: z.string().min(1),
		siklar: z.array(z.string().min(1)).min(2).max(5),
		// Doğru şıkkın sırası, 0'dan başlar (0 = A).
		dogru: z.number().int().min(0),
		aciklama: z.string(),
		konu: z.string().min(1),
	})
	.refine((s) => s.dogru < s.siklar.length, {
		message: 'dogru, şık sayısından küçük olmalı',
		path: ['dogru'],
	});

// Parça başına deneme testi: src/data/testler/modul-14-parca-1.json
const testler = defineCollection({
	loader: glob({ pattern: '*.json', base: './src/data/testler' }),
	schema: z
		.object({
			modul: z.string().min(1),
			parca: z.number().int().min(1),
			sorular: z.array(soru).length(SORU_SAYISI),
		})
		.refine((t) => new Set(t.sorular.map((s) => s.id)).size === t.sorular.length, {
			message: 'Aynı testte iki soru aynı id ile olamaz',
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
		// İç linkleme için ilgili modüllerin id'leri ("modul-7" gibi).
		ilgiliModuller: z.array(z.string()).default([]),
		// İsteğe bağlı SSS; FAQPage yapılandırılmış verisine dönüşür.
		sss: z.array(z.object({ soru: z.string().min(1), cevap: z.string().min(1) })).default([]),
		// true ise yayınlanmaz.
		taslak: z.boolean().default(false),
	}),
});

export const collections = { moduller, testler, rehber };
