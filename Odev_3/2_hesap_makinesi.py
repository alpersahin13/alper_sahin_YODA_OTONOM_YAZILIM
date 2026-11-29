"""
2_hesap_makinesi.py - Basit Hesap Makinesi

Menü üzerinden toplama, çıkarma, çarpma ve bölme yapar.
Yapılan işlemler bir listede tutulur ve "Geçmiş" seçeneğiyle görüntülenir.
Kullanıcı "Çıkış" seçene kadar program çalışmaya devam eder.

Çalıştırma:  python 2_hesap_makinesi.py
"""

import math


# ---------- İşlem fonksiyonları: her biri sonucu döndürür ----------

def topla(sayi1, sayi2):
    return sayi1 + sayi2


def cikar(sayi1, sayi2):
    return sayi1 - sayi2


def carp(sayi1, sayi2):
    return sayi1 * sayi2


def bol(sayi1, sayi2):
    # Sıfıra bölme kontrolü burada da yapılıyor; bölen 0 ise
    # ZeroDivisionError fırlatılır ve çağıran yerde yakalanır.
    if sayi2 == 0:
        raise ZeroDivisionError("Bir sayı sıfıra bölünemez.")
    return sayi1 / sayi2


# Menü seçeneklerini bir sözlükte tutuyorum.
# Anahtar: menü numarası, değer: (işlemin adı, sembolü, fonksiyonu)
ISLEMLER = {
    "1": ("Toplama", "+", topla),
    "2": ("Çıkarma", "-", cikar),
    "3": ("Çarpma", "*", carp),
    "4": ("Bölme", "/", bol),
}


# ---------- Yardımcı fonksiyonlar ----------

def sayi_al(mesaj):
    """Kullanıcı geçerli bir sayı girene kadar sorar, float olarak döndürür."""
    while True:
        # Türkçe klavyede ondalık için virgül kullanılabildiği için 2,5 -> 2.5 yapıyoruz.
        girdi = input(mesaj).strip().replace(",", ".")
        try:
            sayi = float(girdi)
        except ValueError:
            print("  Uyarı: Lütfen geçerli bir sayı giriniz (örn: 12 veya 3.5).")
            continue

        # float("inf") veya float("nan") gibi özel değerleri kabul etmiyoruz.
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
    """Seçilen işlemi yapar, sonucu yazdırır ve geçmiş listesine ekler."""
    islem_adi, sembol, islem_fonksiyonu = ISLEMLER[secim]

    sayi1 = sayi_al("Birinci sayı: ")
    sayi2 = sayi_al("İkinci sayı : ")

    try:
        sonuc = islem_fonksiyonu(sayi1, sayi2)
    except ZeroDivisionError as hata:
        print(f"  Hata: {hata}")
        return  # Hatalı işlem geçmişe eklenmez.

    # f-string içinde :.2f ondalık kısmı iki basamakla gösterir.
    islem_metni = f"{sayi1:.2f} {sembol} {sayi2:.2f} = {sonuc:.2f}"
    print(f"Sonuç: {islem_metni}")
    gecmis.append(islem_metni)


def gecmisi_goster(gecmis):
    if not gecmis:  # Liste boşsa
        print("Henüz hiç işlem yapılmadı.")
        return

    print("\n------ İŞLEM GEÇMİŞİ ------")
    # enumerate ile hem sıra numarasını hem de elemanı alıyoruz.
    for sira, islem in enumerate(gecmis, start=1):
        print(f"{sira}. {islem}")


def main():
    gecmis = []  # Yapılan işlemler burada tutulur.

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
