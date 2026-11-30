import math


def topla(sayi1, sayi2):
    return sayi1 + sayi2


def cikar(sayi1, sayi2):
    return sayi1 - sayi2


def carp(sayi1, sayi2):
    return sayi1 * sayi2


# Bölen 0 ise hata fırlatılır, menüde yakalanır
def bol(sayi1, sayi2):
    if sayi2 == 0:
        raise ZeroDivisionError("Bir sayı sıfıra bölünemez.")
    return sayi1 / sayi2


# Menü numarası -> (işlem adı, sembol, fonksiyon)
ISLEMLER = {
    "1": ("Toplama", "+", topla),
    "2": ("Çıkarma", "-", cikar),
    "3": ("Çarpma", "*", carp),
    "4": ("Bölme", "/", bol),
}


def sayi_al(mesaj):
    while True:
        # Virgüllü girişleri de kabul etmek için virgülü noktaya çeviriyoruz
        girdi = input(mesaj).strip().replace(",", ".")
        try:
            sayi = float(girdi)
        except ValueError:
            print("  Uyarı: Lütfen geçerli bir sayı giriniz (örn: 12 veya 3.5).")
            continue

        # inf veya nan gibi değerleri kabul etmiyoruz
        if not math.isfinite(sayi):
            print("  Uyarı: Lütfen sonlu bir sayı giriniz.")
            continue

        return sayi


def menuyu_goster():
    print("\n------ HESAP MAKİNESİ ------")
    for numara, (ad, sembol, _) in ISLEMLER.items():
        print(f"{numara}. {ad} ({sembol})")
    print("5. Geçmiş")
    print("6. Çıkış")


def islem_yap(secim, gecmis):
    islem_adi, sembol, islem_fonksiyonu = ISLEMLER[secim]

    sayi1 = sayi_al("Birinci sayı: ")
    sayi2 = sayi_al("İkinci sayı : ")

    try:
        sonuc = islem_fonksiyonu(sayi1, sayi2)
    except ZeroDivisionError as hata:
        print(f"  Hata: {hata}")
        return

    islem_metni = f"{sayi1:.2f} {sembol} {sayi2:.2f} = {sonuc:.2f}"
    print(f"Sonuç: {islem_metni}")
    # Başarılı işlemler geçmiş listesine eklenir
    gecmis.append(islem_metni)


def gecmisi_goster(gecmis):
    if not gecmis:
        print("Henüz hiç işlem yapılmadı.")
        return

    print("\n------ İŞLEM GEÇMİŞİ ------")
    for sira, islem in enumerate(gecmis, start=1):
        print(f"{sira}. {islem}")


def main():
    # Yapılan işlemler bu listede tutulur
    gecmis = []

    try:
        while True:
            menuyu_goster()
            secim = input("Seçiminiz (1-6): ").strip()

            if secim in ISLEMLER:
                islem_yap(secim, gecmis)
            elif secim == "5":
                gecmisi_goster(gecmis)
            elif secim == "6":
                break
            else:
                print("  Uyarı: Geçersiz seçim, lütfen 1-6 arasında bir sayı giriniz.")
    except (KeyboardInterrupt, EOFError):
        print()

    print("Hesap makinesi kapatıldı. Görüşmek üzere!")


if __name__ == "__main__":
    main()
