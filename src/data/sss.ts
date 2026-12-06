// /sss/ sayfasının soruları. Yalnızca doğrulanmış bilgiler; yeni bilgi eklenirken kaynağı Alper onaylar.
export const sss: { soru: string; cevap: string }[] = [
	{
		soru: 'Sitedeki deneme testleri ücretsiz mi?',
		cevap: 'Evet. Üyelik ya da ödeme yok. Modülünü seç, 10 soruluk testi çöz; her cevaptan sonra doğrusu ve açıklaması gelir.',
	},
	{
		soru: 'Sorular gerçek sınav soruları mı?',
		cevap:
			'Hayır, deneme sorularıdır. Havacılık Modül bağımsız bir sınav hazırlık uygulamasıdır ve Sivil Havacılık Genel Müdürlüğü (SHGM) ile bağlantısı yoktur.',
	},
	{
		soru: 'Deneme testindeki sorular nasıl seçiliyor?',
		cevap:
			'Her parça sınavı için 10 soru, gerçek sınavdaki konu dağılımına göre seçilir: sınavda hangi konudan çok soru geliyorsa testte de o konudan daha çok soru vardır. Her modülün sayfasında bu dağılım tablo olarak yazar.',
	},
	{
		soru: 'Geçme notu kaç?',
		cevap: 'Her parça sınavında %75. Deneme testinin sonunda puanın bu eşikle karşılaştırılır.',
	},
	{
		soru: 'Hangi lisanslar var?',
		cevap: 'B1 (mekanik) ve B2 (aviyonik). Sitede B1 için 13, B2 için 12 modül var; bunların 10 tanesi iki lisansta ortak.',
	},
	{
		soru: 'Uygulamada neler var?',
		cevap:
			'300+ konu anlatımı, toplamda 8000+ soru (hepsi sınav tarzında), gerçek sınavla birebir deneme sınavları (aynı konu dağılımı, aynı soru sayısı, aynı süre), sınav takvimi ve kalınan modül için tekrar girme takibi.',
	},
	{
		soru: 'Uygulama ücretli mi?',
		cevap: 'Hayır, tamamen ücretsiz.',
	},
	{
		soru: 'Android sürümü var mı?',
		cevap: 'Şu an yalnızca iPhone için. Android sürümü yakında.',
	},
	{
		soru: 'Bir soruda hata gördüm, nasıl bildiririm?',
		cevap:
			'Soruyu cevapladıktan sonra açıklamanın altındaki “Bu soruda hata var” bağlantısına dokun. Soru kimliği dolu bir e-posta açılır; hatayı yazıp gönder.',
	},
];
