// Site haritası: /sitemap.xml. Derlemede modül, test ve rehber koleksiyonlarından üretilir.
// Yeni bir sabit sayfa eklenirse SABIT listesine de yazılır.
import type { APIRoute } from 'astro';
import { modulleriAl, testleriAl, testAnahtari } from '../lib/moduller';
import { rehberleriAl, tarihMakine } from '../lib/rehber';

const SABIT = ['/', '/rehber/', '/sss/', '/destek/', '/iletisim/', '/gizlilik/', '/kosullar/'];

export const GET: APIRoute = async ({ site }) => {
	const [moduller, testler, rehberler] = await Promise.all([modulleriAl(), testleriAl(), rehberleriAl()]);
	const adresler: { yol: string; tarih?: string }[] = [
		...SABIT.map((yol) => ({ yol })),
		...moduller.flatMap((m) => [
			{ yol: `/${m.id}/` },
			// Parça sayfaları yalnızca çok parçalı modüllerde ve testi hazır parçalar için vardır
			...(m.parcalar.length > 1
				? m.parcalar.filter((p) => testler.has(testAnahtari(m.numara, p.no))).map((p) => ({ yol: `/${m.id}/parca-${p.no}/` }))
				: []),
		]),
		...rehberler.filter((r) => !r.data.taslak).map((r) => ({ yol: `/rehber/${r.id}/`, tarih: tarihMakine(r.data.guncelleme) })),
	];
	const satirlar = adresler.map(
		(a) => `  <url><loc>${new URL(a.yol, site).href}</loc>${a.tarih ? `<lastmod>${a.tarih}</lastmod>` : ''}</url>`,
	);
	return new Response(
		`<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${satirlar.join('\n')}\n</urlset>\n`,
		{ headers: { 'Content-Type': 'application/xml; charset=utf-8' } },
	);
};
