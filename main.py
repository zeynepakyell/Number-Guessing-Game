import random

# Sayi tahmin oyunu - Gun 5: Skor sistemi eklendi


def zorluk_sec():
    print("\nZorluk sec:")
    print("1 - Kolay   (1-50,  10 hak)")
    print("2 - Orta    (1-100, 7 hak)")
    print("3 - Zor     (1-200, 5 hak)")

    secim = input("Seciminiz (1/2/3): ")

    if secim == "1":
        return 1, 50, 10, 1
    elif secim == "3":
        return 1, 200, 5, 3
    else:
        return 1, 100, 7, 2


def oyunu_oyna():
    alt_sinir, ust_sinir, tahmin_hakki, zorluk_carpani = zorluk_sec()
    baslangic_hakki = tahmin_hakki
    gizli_sayi = random.randint(alt_sinir, ust_sinir)

    print(f"\n{alt_sinir} ile {ust_sinir} arasinda bir sayi tuttum, bil bakalim!")
    print(f"Toplam {tahmin_hakki} tahmin hakkin var.\n")

    while tahmin_hakki > 0:
        tahmin = int(input("Tahminin: "))
        tahmin_hakki -= 1

        if tahmin < gizli_sayi:
            print(f"Daha buyuk soyle! (Kalan hak: {tahmin_hakki})")
        elif tahmin > gizli_sayi:
            print(f"Daha kucuk soyle! (Kalan hak: {tahmin_hakki})")
        else:
            kullanilan_hak = baslangic_hakki - tahmin_hakki
            kalan_hak_puani = tahmin_hakki + 1
            skor = kalan_hak_puani * 10 * zorluk_carpani
            print("Tebrikler, dogru bildin!")
            print(f"{kullanilan_hak} hak kullandin, kazandigin skor: {skor}")
            return skor

        if tahmin_hakki == 0:
            print(f"Haklarin bitti! Dogru sayi: {gizli_sayi}")
    return 0


def main():
    print("Sayi tahmin oyununa hos geldin!")
    toplam_skor = 0

    while True:
        toplam_skor += oyunu_oyna()
        print(f"Toplam skorun: {toplam_skor}")

        tekrar = input("\nTekrar oynamak ister misin? (e/h): ").lower()
        if tekrar != "e":
            print(f"Oynadigin icin tesekkurler! Toplam skorun: {toplam_skor}")
            break


if __name__ == "__main__":
    main()