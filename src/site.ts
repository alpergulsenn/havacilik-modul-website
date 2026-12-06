// Sitenin tek yerden değişen sabitleri.

// App Store bilgileri uygulama yayına girince doldurulur (görev 6.x).
// APP_ID dolunca akıllı banner (apple-itunes-app) kendiliğinden eklenir.
export const APP_ID: string | null = null;
export const APP_STORE_URL: string | null = APP_ID ? `https://apps.apple.com/tr/app/id${APP_ID}` : null;

export const DESTEK_EPOSTA = 'destek@havacilikmodul.com';
export const INSTAGRAM_URL = 'https://www.instagram.com/havacilikmodul/';
// Bağlantılar gelince doldurulur; boşken alt bilgide görünmez.
export const YOUTUBE_URL: string | null = 'https://www.youtube.com/@havacilikmodul';
export const LINKEDIN_URL: string | null = 'https://www.linkedin.com/company/havac%C4%B1l%C4%B1k-mod%C3%BCl/';
export const SITE_ADI = 'Havacılık Modül';
