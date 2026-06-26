import random

def zorluk_sec():
    print("\nZorluk sec:")
    print("1 - Kolay   (1-50,  10 hak)")
    print("2 - Orta    (1-100, 7 hak)")
    print("3 - Zor     (1-200, 5 hak)")

    secim = input("Seciminiz (1/2/3): ")

    if secim == "1":
        return 1, 50, 10
    elif secim == "3":
        return 1, 200, 5
    else:
        return 1, 100, 7

def oyunu_oyna():
    alt_sinir, ust_sinir, tahmin_hakki = zorluk_sec()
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
            print("Tebrikler, dogru bildin!")
            return

        if tahmin_hakki == 0:
            print(f"Haklarin bitti! Dogru sayi: {gizli_sayi}")


def main():
    print("Sayi tahmin oyununa hos geldin!")

    while True:
        oyunu_oyna()
        tekrar = input("\nTekrar oynamak ister misin? (e/h): ").lower()
        if tekrar != "e":
            print("Oynadigin icin tesekkurler, gorusmek uzere!")
            break


if __name__ == "__main__":
    main()