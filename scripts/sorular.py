#!/usr/bin/env python3
"""Ham veriden site verisini üretir. Çalıştırma: npm run sorular

Okur (depoya girmez, _ham/ gitignore'da):
  _ham/soru-sablonu.xlsx   Modüller, Denemeler (parça süreleri), Konular (sınavdaki soru sayıları)
  _ham/sorular/**/*.json   Uygulamanın konu başına soru dosyaları (olduğu gibi atılır)

Yazar (depoya girer, sitede herkese açıktır):
  src/data/yapi.json                    Modüller, lisanslar, parçalar, süreler, konular
  src/data/testler/modul-N-parca-K.json Parça başına 10 deneme sorusu, yalnızca gerekli alanlar

Uygulama JSON'larındaki iç alanlar (model, kaynak, kor_cevap, zorluk vb.) siteye yazılmaz.
"""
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

    YAPI.write_text(json.dumps(moduller, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    TESTLER.mkdir(parents=True, exist_ok=True)
    for eski in TESTLER.glob("*.json"):
        eski.unlink()

    print(f"yapi.json: {len(moduller)} modül, {sum(len(m['parcalar']) for m in moduller)} parça")
    if atlanan:
        print(f"Şüpheli ya da hatalı olduğu için atlanan soru: {atlanan}")
    for m in moduller:
        for p in m["parcalar"]:
            mevcut = havuz.get((m["numara"], p["no"]), {})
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
