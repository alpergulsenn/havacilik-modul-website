#!/usr/bin/env python3
"""Ham veriden site verisini üretir. Çalıştırma: npm run sorular

Okur (depoya girmez, _ham/ gitignore'da):
  _ham/soru-sablonu.xlsx   Modüller, Denemeler (parça süreleri), Konular (sınavdaki soru sayıları)
  _ham/sorular/**/*.json   Uygulamanın konu başına soru dosyaları (olduğu gibi atılır)
  _ham/sorular/ModulNN.json Hazır deneme testi: modül başına 10 soruluk liste (her soruda modul, parca,
                           konu_kodu, konu, soru, siklar, cevap, aciklama). Varsa o modül için havuz yerine
                           bu dosya olduğu gibi kullanılır.

Excel ile SHT-66 (25.08.2026 değişikliği) AMC1 Ek-3 ayrışan yerlerde talimat geçerlidir
(Alper onayı, 7 Aralık 2026). Düzeltmeler TALIMAT_* tablolarındadır; Excel dosyasına dokunulmaz.
TALIMAT_LISTE'deki parçalarda (M9, M10) talimatın konu kodları uygulamanınkiyle eşleşmediği için
test sorusu seçimi Excel listesiyle yapılır.

Yazar (depoya girer, sitede herkese açıktır):
  src/data/yapi.json                    Modüller, lisanslar, parçalar, süreler, konular
  src/data/testler/modul-N-parca-K.json Tek parçalı modülde 10 deneme sorusu, yalnızca gerekli alanlar
  src/data/testler/modul-N.json         Çok parçalı modülde parçalardan bağımsız tek 10 soruluk test

Uygulama JSON'larındaki iç alanlar (model, kaynak, kor_cevap, zorluk vb.) siteye yazılmaz.
"""
import copy
import hashlib
import json
import sys
from pathlib import Path

import openpyxl

KOK = Path(__file__).resolve().parent.parent
HAM = KOK / "_ham"
EXCEL = HAM / "soru-sablonu.xlsx"
SORU_KLASORU = HAM / "sorular"
YAPI = KOK / "src" / "data" / "yapi.json"
TESTLER = KOK / "src" / "data" / "testler"

TEST_SORU_SAYISI = 10

# Excel lisans bilgisi taşımıyor. Uygulamadaki dağılım (Alper onayı, 5 Aralık 2026):
# B1 mekanik 13 modül, B2 aviyonik 12 modül; 1-10 ortak.
B1 = {"1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "15", "17"}
B2 = {"1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "13", "14"}


# (modül, parça): {konu kodu: sınavdaki soru sayısı}
TALIMAT_SORU = {
    ("1", 1): {"B1.1": 6, "B2.1": 5, "B3.1": 5},
    ("1", 2): {"B1.1": 12, "B2.1": 3},
    ("5", 1): {"B1.1": 4, "B2.1": 6, "B3.1": 4, "B4.1": 6, "B5.1": 3, "B6.1": 4, "B7.1": 6},
    ("6", 1): {"B4.2": 5},
    ("8", 1): {"B4.1": 4, "B5.1": 2},
}
# (modül, parça, konu kodu): bölüm adı
TALIMAT_BOLUM = {("8", 1, "B4.1"): "Yüksek Hızlı Hava Akışı"}
# (modül, parça): Excel'de hiç olmayan konular (kod, ad, soru)
TALIMAT_EK = {
    ("11", 3): [("B9.1", "Kabin Sistemleri (ATA 44)", 2), ("B10.1", "Bilgilendirme Sistemleri (ATA 46)", 2)],
}
# (modül, parça): konu listesi talimattakinden farklı kurulmuş; tablo olduğu gibi talimattan (ad, soru)
TALIMAT_LISTE = {
    ("9", 1): [("Genel", 3), ("İnsan Performansı ve Sınırlamalar", 3), ("Sosyal Psikoloji", 2),
               ("Performansı Etkileyen Faktörler", 3), ("Fiziksel Çevre", 2), ("Görevler", 2), ("İletişim", 3),
               ("İnsan Hatası", 4), ("Güvenlik Yönetimi", 2), ("\"Dirty Dozen\" ve Risk Azaltma", 4)],
    ("10", 1): [("Düzenleyici Çerçeve", 5), ("Onaylayıcı Personel - Bakım", 7), ("Onaylı Bakım Kuruluşları", 6),
                ("Bağımsız Onaylayıcı Personel", 4), ("Hava Operasyonları", 4),
                ("Hava Aracı, Parça ve Cihazların Sertifikasyonu", 4), ("Sürekli Uçuşa Elverişlilik", 7),
                ("Sürekli Uçuşa Elverişlilikte Denetim İlkeleri", 3),
                ("Geçerli Ulusal ve Uluslararası Gereklilikler", 3), ("Havacılık Bakımında Siber Güvenlik", 1)],
}
TALIMAT_SURE = {("13", 2): 130}
# Sonuç bu toplamları tutmazsa script durur (SHT-66 Ek-3, 2. Modül soru sayıları)
TALIMAT_TOPLAM = {("1", 1): 16, ("1", 2): 18, ("5", 1): 33, ("6", 1): 69, ("8", 1): 24,
                  ("9", 1): 28, ("10", 1): 44, ("11", 3): 31}


def talimata_gore(moduller):
    """Excel verisinin talimata göre düzeltilmiş kopyası."""
    sonuc = copy.deepcopy(moduller)
    for m in sonuc:
        for p in m["parcalar"]:
            a = (m["numara"], p["no"])
            for k in p["konular"]:
                k["soru"] = TALIMAT_SORU.get(a, {}).get(k["kod"], k["soru"])
                k["bolum"] = TALIMAT_BOLUM.get((*a, k["kod"]), k["bolum"])
            p["konular"] += [{"kod": kod, "bolum": ad, "ad": ad, "soru": soru}
                             for kod, ad, soru in TALIMAT_EK.get(a, [])]
            if a in TALIMAT_LISTE:
                p["konular"] = [{"kod": f"{a[0]}.{i}", "bolum": ad, "ad": ad, "soru": soru}
                                for i, (ad, soru) in enumerate(TALIMAT_LISTE[a], 1)]
            p["sure"] = TALIMAT_SURE.get(a, p["sure"])
            p["soruSayisi"] = sum(k["soru"] for k in p["konular"])
            if a in TALIMAT_TOPLAM and p["soruSayisi"] != TALIMAT_TOPLAM[a]:
                sys.exit(f"HATA: Modül {a[0]} Parça {a[1]} toplamı {p['soruSayisi']}, talimatta {TALIMAT_TOPLAM[a]}.")
    return sonuc


def satirlar(wb, sayfa):
    """Başlık satırını atlayıp ilk hücresi dolu satırları döndürür."""
    for r in list(wb[sayfa].iter_rows(values_only=True))[1:]:
        if r and r[0] not in (None, "") and str(r[0]).strip().isdigit():
            yield r


def yapi_oku():
    wb = openpyxl.load_workbook(EXCEL, read_only=True, data_only=True)
    moduller = {}
    for no, ad, parca_sayisi, *_ in satirlar(wb, "Modüller"):
        no = str(no).strip()
        lisanslar = [l for l, s in (("B1", B1), ("B2", B2)) if no in s]
        if not lisanslar:
            sys.exit(f"HATA: Modül {no} için lisans tanımlı değil (scripts/sorular.py, B1/B2).")
        moduller[no] = {"id": f"modul-{no}", "numara": no, "ad": str(ad).strip(),
                        "lisanslar": lisanslar, "parcalar": {}}
        for k in range(1, int(parca_sayisi) + 1):
            moduller[no]["parcalar"][k] = {"no": k, "ad": None, "sure": None, "soruSayisi": 0, "konular": []}

    for no, parca, ad, sure, *_ in satirlar(wb, "Denemeler"):
        p = moduller[str(no).strip()]["parcalar"][int(parca)]
        p["ad"] = str(ad).strip()
        p["sure"] = int(sure) if sure not in (None, "") else None

    for no, parca, kod, bolum, konu, sayi, *_ in satirlar(wb, "Konular"):
        p = moduller[str(no).strip()]["parcalar"][int(parca)]
        sayi = int(sayi or 0)
        p["konular"].append({"kod": str(kod).strip(), "bolum": str(bolum).strip(),
                             "ad": str(konu).strip(), "soru": sayi})
        p["soruSayisi"] += sayi

    sonuc = []
    for m in sorted(moduller.values(), key=lambda m: int(m["numara"])):
        m["parcalar"] = [p for _, p in sorted(m["parcalar"].items())]
        for p in m["parcalar"]:
            if not p["ad"]:
                p["ad"] = m["ad"] if len(m["parcalar"]) == 1 else f'{m["ad"]} - {p["no"]}'
        sonuc.append(m)
    return sonuc


def kisa_hash(metin):
    return hashlib.sha1(metin.strip().encode("utf-8")).hexdigest()[:8]


def sorulari_oku():
    """(modül, parça) -> {konu kodu: [soru, ...]}"""
    havuz, atlanan = {}, 0
    for dosya in sorted(SORU_KLASORU.rglob("*.json")):
        d = json.loads(dosya.read_text(encoding="utf-8-sig"))
        if isinstance(d, list):  # hazır test dosyası, hazir_testleri_oku() okur
            continue
        anahtar = (str(d["modul"]), int(d["parca"]))
        for s in d.get("sorular", []):
            harfler = [h for h in "ABCDE" if str(s.get("siklar", {}).get(h, "")).strip()]
            cevap = s.get("cevap")
            # Kör çözümde farklı cevap çıkan sorular şüpheli sayılır, sitede gösterilmez.
            if cevap not in harfler or (s.get("kor_cevap") and s["kor_cevap"] != cevap):
                atlanan += 1
                continue
            havuz.setdefault(anahtar, {}).setdefault(d["kod"], []).append({
                "id": f'm{anahtar[0]}p{anahtar[1]}-{kisa_hash(s["soru"])}',
                "soru": s["soru"].strip(),
                "siklar": [s["siklar"][h].strip() for h in harfler],
                "dogru": harfler.index(cevap),
                "aciklama": (s.get("aciklama") or "").strip(),
                "konu": d["konu"].strip(),
            })
    return havuz, atlanan


def hazir_testleri_oku():
    """Liste biçimli hazır test dosyaları -> {(modül, parça): [soru, ...]}"""
    testler = {}
    for dosya in sorted(SORU_KLASORU.rglob("*.json")):
        d = json.loads(dosya.read_text(encoding="utf-8-sig"))
        if not isinstance(d, list):
            continue
        for s in d:
            harfler = [h for h in "ABCDE" if str(s.get("siklar", {}).get(h, "")).strip()]
            ad = f'{dosya.name} {s.get("id")}'
            if s.get("cevap") not in harfler:
                sys.exit(f"HATA: {ad}: cevap şıklar arasında değil.")
            if not str(s.get("aciklama", "")).strip():
                sys.exit(f"HATA: {ad}: açıklama boş.")
            # ModulNN_ParcaK.json (parçaya özel dosya), aynı parçayı içeren ModulNN.json dosyasının yerine geçer.
            kaynak = "parca" if "_parca" in dosya.name.lower() else "modul"
            testler.setdefault((kaynak, str(s["modul"]), int(s["parca"])), []).append({
                "id": str(s["id"]),
                "soru": s["soru"].strip(),
                "siklar": [s["siklar"][h].strip() for h in harfler],
                "dogru": harfler.index(s["cevap"]),
                "aciklama": s["aciklama"].strip(),
                "konu": (s.get("konu") or "").strip(),
            })
    sonuc = {}
    for (kaynak, modul, parca), sorular in sorted(testler.items(), key=lambda t: t[0][0] != "parca"):
        if len({q["id"] for q in sorular}) != len(sorular):
            sys.exit(f"HATA: Modül {modul} Parça {parca}: aynı id iki kez var.")
        sonuc.setdefault((modul, parca), sorular)  # parçaya özel dosya önce gelir, öncelik onundur
    return sonuc


def paylastir(konular, mevcut, toplam):
    """Test sorularını konulara sınavdaki ağırlıklarına göre dağıtır (en büyük kalan yöntemi)."""
    adaylar = [k for k in konular if mevcut.get(k["kod"])]
    secim = {k["kod"]: 0 for k in adaylar}
    kalan = toplam
    while kalan > 0 and adaylar:
        agirlik = sum(max(k["soru"], 1) for k in adaylar)
        paylar = {k["kod"]: kalan * max(k["soru"], 1) / agirlik for k in adaylar}
        verilen = 0
        for k in adaylar:
            ek = min(int(paylar[k["kod"]]), len(mevcut[k["kod"]]) - secim[k["kod"]])
            secim[k["kod"]] += ek
            verilen += ek
        # Kalan tek tek, en büyük kesirden başlayarak
        for k in sorted(adaylar, key=lambda k: paylar[k["kod"]] % 1, reverse=True):
            if verilen >= kalan:
                break
            if secim[k["kod"]] < len(mevcut[k["kod"]]):
                secim[k["kod"]] += 1
                verilen += 1
        kalan -= verilen
        adaylar = [k for k in adaylar if secim[k["kod"]] < len(mevcut[k["kod"]])]
        if verilen == 0:
            break
    return secim


def main():
    if not EXCEL.exists():
        sys.exit(f"HATA: {EXCEL.relative_to(KOK)} bulunamadı.")
    moduller = yapi_oku()
    havuz, atlanan = sorulari_oku()
    hazir = hazir_testleri_oku()

    duzeltilmis = talimata_gore(moduller)
    YAPI.write_text(json.dumps(duzeltilmis, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    TESTLER.mkdir(parents=True, exist_ok=True)
    for eski in TESTLER.glob("*.json"):
        eski.unlink()

    print(f"yapi.json: {len(moduller)} modül, {sum(len(m['parcalar']) for m in moduller)} parça")
    if atlanan:
        print(f"Şüpheli ya da hatalı olduğu için atlanan soru: {atlanan}")
    for m, md in zip(moduller, duzeltilmis):
        for p, pd in zip(m["parcalar"], md["parcalar"]):
            if (m["numara"], p["no"]) not in TALIMAT_LISTE:
                p = pd
            anahtar = (m["numara"], p["no"])
            hz = hazir.get(anahtar, [])
            if len(hz) == TEST_SORU_SAYISI:  # tam 10 hazır soru: olduğu gibi test olur
                for q in hz:
                    if not q["konu"]:  # konu adı boşsa (ör. M9 B10.1, B11.1) modül adı kullanılır
                        print(f'  UYARI: {q["id"]} konu adı boş, "{m["ad"]}" yazıldı.')
                        q["konu"] = m["ad"]
                hedef = TESTLER / f'modul-{m["numara"]}-parca-{p["no"]}.json'
                hedef.write_text(json.dumps({"modul": m["numara"], "parca": p["no"], "sorular": hz},
                                            ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
                print(f'  Modül {m["numara"]} Parça {p["no"]}: hazır test, 10 soru -> {hedef.relative_to(KOK)}')
                continue
            if hz:
                print(f'  Modül {m["numara"]} Parça {p["no"]}: {len(hz)} hazır soru var, {TEST_SORU_SAYISI} gerekiyor. Test üretilmedi.')
                continue
            mevcut = havuz.get(anahtar, {})
            adet = sum(len(v) for v in mevcut.values())
            ad = f'Modül {m["numara"]} Parça {p["no"]}'
            if adet < TEST_SORU_SAYISI:
                if adet:
                    print(f"  {ad}: {adet} soru var, {TEST_SORU_SAYISI} gerekiyor. Test üretilmedi.")
                continue
            secim = paylastir(p["konular"], mevcut, TEST_SORU_SAYISI)
            sorular = []
            for k in p["konular"]:
                # Sabit seçim: aynı dosyalar her çalıştırmada aynı soruları verir.
                sorular += sorted(mevcut.get(k["kod"], []), key=lambda s: s["id"])[: secim.get(k["kod"], 0)]
            hedef = TESTLER / f'modul-{m["numara"]}-parca-{p["no"]}.json'
            hedef.write_text(json.dumps({"modul": m["numara"], "parca": p["no"], "sorular": sorular},
                                        ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
            print(f"  {ad}: {adet} sorudan {len(sorular)} seçildi -> {hedef.relative_to(KOK)}")


if __name__ == "__main__":
    main()
