import os

# Dosyaları programın bulunduğu klasörde arıyoruz
PROGRAM_KLASORU = os.path.dirname(os.path.abspath(__file__))
VERI_DOSYASI = os.path.join(PROGRAM_KLASORU, "surus_verisi.csv")
SONUC_DOSYASI = os.path.join(PROGRAM_KLASORU, "sonuc.txt")

HIZ_LIMITI = 30


def veriyi_oku(dosya_yolu):
    olcumler = []
    eksik_sayisi = 0
    hatali_sayisi = 0

    with open(dosya_yolu, "r", encoding="utf-8") as dosya:
        satirlar = dosya.readlines()

    # İlk satır başlık olduğu için atlanıyor
    for satir in satirlar[1:]:
        satir = satir.strip()
        if satir == "":
            continue

        # "15,25.6" -> ["15", "25.6"]
        parcalar = satir.split(",")

        try:
            zaman = int(parcalar[0].strip())
        except (ValueError, IndexError):
            hatali_sayisi += 1
            continue

        # Hız değeri boşsa eksik ölçüm olarak sayılır
        if len(parcalar) < 2 or parcalar[1].strip() == "":
            eksik_sayisi += 1
            continue

        try:
            hiz = float(parcalar[1].strip())
        except ValueError:
            hatali_sayisi += 1
            continue

        olcumler.append((zaman, hiz))

    return olcumler, eksik_sayisi, hatali_sayisi


def ortalama_hiz_hesapla(olcumler):
    if not olcumler:
        return 0.0
    toplam_hiz = sum(hiz for _, hiz in olcumler)
    return toplam_hiz / len(olcumler)


def maksimum_hiz_bul(olcumler):
    en_yuksek_zaman, en_yuksek_hiz = olcumler[0]
    for zaman, hiz in olcumler:
        if hiz > en_yuksek_hiz:
            en_yuksek_hiz = hiz
            en_yuksek_zaman = zaman
    return en_yuksek_hiz, en_yuksek_zaman


# Ölçümler 1 saniye aralıklı, bu yüzden her 0 hız 1 saniye duruş demek
def durma_suresi_hesapla(olcumler):
    durma_sayisi = 0
    for _, hiz in olcumler:
        if hiz == 0:
            durma_sayisi += 1
    return durma_sayisi


def limit_asimi_say(olcumler, limit=HIZ_LIMITI):
    return len([hiz for _, hiz in olcumler if hiz > limit])


# km/h -> m/s için 3.6'ya bölüp topluyoruz (metre)
def mesafe_hesapla(olcumler):
    return sum(hiz / 3.6 for _, hiz in olcumler)


def rapor_olustur(olcumler, eksik_sayisi, hatali_sayisi):
    toplam_satir = len(olcumler) + eksik_sayisi + hatali_sayisi
    ortalama = ortalama_hiz_hesapla(olcumler)
    maks_hiz, maks_zaman = maksimum_hiz_bul(olcumler)
    durma = durma_suresi_hesapla(olcumler)
    asim = limit_asimi_say(olcumler)
    mesafe = mesafe_hesapla(olcumler)

    satirlar = [
        "===== SÜRÜŞ VERİSİ ANALİZ RAPORU =====",
        f"Toplam ölçüm sayısı (dosyadaki)   : {toplam_satir}",
        f"Geçerli ölçüm sayısı              : {len(olcumler)}",
        f"Eksik (hız değeri boş) ölçüm      : {eksik_sayisi}",
    ]
    if hatali_sayisi > 0:
        satirlar.append(f"Okunamayan hatalı satır           : {hatali_sayisi}")
    satirlar += [
        f"Ortalama hız                      : {ortalama:.2f} km/h",
        f"Maksimum hız                      : {maks_hiz:.1f} km/h ({maks_zaman}. saniyede)",
        f"Aracın durduğu süre (hız = 0)     : {durma} saniye",
        f"Hız limiti ({HIZ_LIMITI} km/h) aşım sayısı  : {asim} ölçüm",
        f"Yaklaşık kat edilen mesafe (bonus): {mesafe:.2f} metre",
        "=======================================",
    ]
    return satirlar


def sonuclari_kaydet(satirlar, dosya_yolu):
    with open(dosya_yolu, "w", encoding="utf-8") as dosya:
        for satir in satirlar:
            dosya.write(satir + "\n")


def main():
    try:
        olcumler, eksik_sayisi, hatali_sayisi = veriyi_oku(VERI_DOSYASI)
    # CSV dosyası yoksa program çökmeden uyarı verir
    except FileNotFoundError:
        print(f"Hata: '{os.path.basename(VERI_DOSYASI)}' dosyası bulunamadı.")
        print("Lütfen CSV dosyasının bu programla aynı klasörde olduğundan emin olun.")
        return
    except PermissionError:
        print("Hata: Veri dosyasını okuma izni yok.")
        return

    if not olcumler:
        print("Hata: Dosyada hesaplama yapılabilecek geçerli bir ölçüm bulunamadı.")
        return

    rapor = rapor_olustur(olcumler, eksik_sayisi, hatali_sayisi)

    for satir in rapor:
        print(satir)

    try:
        sonuclari_kaydet(rapor, SONUC_DOSYASI)
        print(f"\nSonuçlar '{os.path.basename(SONUC_DOSYASI)}' dosyasına kaydedildi.")
    except OSError:
        print("\nUyarı: Sonuçlar dosyaya kaydedilemedi.")


if __name__ == "__main__":
    main()
