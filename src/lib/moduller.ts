// Modül ve test verisi için ortak yardımcılar (ana sayfa, modül ve parça sayfaları).
import { getCollection, type CollectionEntry } from 'astro:content';

export type Modul = CollectionEntry<'moduller'>['data'] & { id: string };
export type Parca = Modul['parcalar'][number];
export type Test = CollectionEntry<'testler'>['data'];

export async function modulleriAl(): Promise<Modul[]> {
	return (await getCollection('moduller'))
		.map((m) => ({ ...m.data, id: m.id }))
		.sort((a, b) => Number(a.numara) - Number(b.numara));
}

/** Test dosyaları `modul-N-parca-K` adıyla tutulur. */
export async function testleriAl(): Promise<Map<string, Test>> {
	const testler = await getCollection('testler');
	return new Map(testler.map((t) => [t.id, t.data]));
}

export const testAnahtari = (numara: string, parca: number) => `modul-${numara}-parca-${parca}`;

export const modulKodu = (numara: string) => `M${numara.padStart(2, '0')}`;

/** "B1 · B2" ya da tek lisans */
export const lisansMetni = (m: Modul) => m.lisanslar.join(' · ');

/** Tek parçalı modülde test modül sayfasında, çok parçalıda parça sayfasındadır. */
export const parcaAdresi = (m: Modul, no: number) =>
	m.parcalar.length === 1 ? `/modul-${m.numara}/` : `/modul-${m.numara}/parca-${no}/`;

export const toplamSoru = (m: Modul) => m.parcalar.reduce((t, p) => t + p.soruSayisi, 0);
export const toplamSure = (m: Modul) => m.parcalar.reduce((t, p) => t + (p.sure ?? 0), 0);
