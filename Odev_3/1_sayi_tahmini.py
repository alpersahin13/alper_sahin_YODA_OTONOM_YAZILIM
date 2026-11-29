import random

EN_KUCUK_SAYI = 1
EN_BUYUK_SAYI = 100
TAHMIN_HAKKI = 10


def sayi_al(mesaj, alt_sinir, ust_sinir):
    while True:
        girdi = input(mesaj).strip()

        try:
            sayi = int(girdi)
        except ValueError:
            print("  Uyarı: Lütfen harf değil, bir tam sayı giriniz.")
            continue

        if sayi < alt_sinir or sayi > ust_sinir:
            print(f"  Uyarı: Lütfen {alt_sinir} ile {ust_sinir} arasında bir sayı giriniz.")
            continue

        return sayi


def oyun_oyna():
    tutulan_sayi = random.randint(EN_KUCUK_SAYI, EN_BUYUK_SAYI)

    print(f"\n{EN_KUCUK_SAYI} ile {EN_BUYUK_SAYI} arasında bir sayı tuttum.")
    print(f"Bulmak için {TAHMIN_HAKKI} hakkın var. Bol şans!\n")

    for deneme_no in range(1, TAHMIN_HAKKI + 1):
        kalan_hak = TAHMIN_HAKKI - deneme_no + 1
        tahmin = sayi_al(f"Tahmin {deneme_no} (kalan hak: {kalan_hak}): ",
                         EN_KUCUK_SAYI, EN_BUYUK_SAYI)

        if tahmin == tutulan_sayi:
            print(f"\nTebrikler! Sayıyı {deneme_no}. denemede buldun.")
            return
        elif tahmin < tutulan_sayi:
            print("  Daha YÜKSEK bir sayı dene.")
        else:
            print("  Daha DÜŞÜK bir sayı dene.")

    print(f"\nTahmin hakkın bitti. Tuttuğum sayı {tutulan_sayi} idi.")


def tekrar_oynamak_istiyor_mu():
    while True:
        cevap = input("\nTekrar oynamak ister misin? (e/h): ").strip().lower()
        if cevap in ("e", "evet"):
            return True
        if cevap in ("h", "hayır", "hayir"):
            return False
        print("  Uyarı: Lütfen sadece 'e' veya 'h' giriniz.")


def main():
    print("=== SAYI TAHMİNİ OYUNU ===")
    try:
        while True:
            oyun_oyna()
            if not tekrar_oynamak_istiyor_mu():
                break
    except (KeyboardInterrupt, EOFError):
        print()
    print("Oynadığın için teşekkürler, görüşmek üzere!")


if __name__ == "__main__":
    main()
