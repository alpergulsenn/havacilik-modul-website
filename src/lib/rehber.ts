// Rehber yazıları için ortak yardımcılar.
import { getCollection, type CollectionEntry } from 'astro:content';

export type Rehber = CollectionEntry<'rehber'>;

/** Yayındaki yazılar, en yeni güncelleme önce. Taslaklar yalnızca geliştirme sunucusunda görünür. */
export async function rehberleriAl(): Promise<Rehber[]> {
	const hepsi = await getCollection('rehber', (r) => import.meta.env.DEV || !r.data.taslak);
	return hepsi.sort((a, b) => b.data.guncelleme.getTime() - a.data.guncelleme.getTime());
}

const TARIH = new Intl.DateTimeFormat('tr-TR', { day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC' });
const TARIH_KISA = new Intl.DateTimeFormat('tr-TR', { day: '2-digit', month: '2-digit', year: 'numeric', timeZone: 'UTC' });
export const tarihYaz = (d: Date) => TARIH.format(d);
/** 06.12.2026 biçimi, bilgi hücreleri için. */
export const tarihKisa = (d: Date) => TARIH_KISA.format(d);
export const tarihMakine = (d: Date) => d.toISOString().slice(0, 10);

/** Dakikada ~200 kelimeyle okuma süresi, en az 1 dakika. */
export function okumaSuresi(metin = ''): number {
	const kelime = metin.replace(/[#>*_`|[\]()-]/g, ' ').split(/\s+/).filter(Boolean).length;
	return Math.max(1, Math.round(kelime / 200));
}
