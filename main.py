import random

gizli_sayi = random.randint(1, 100)
tahmin_hakki = 7

print("Sayi tahmin oyununa hos geldin!")
print("1 ile 100 arasinda bir sayi tuttum, bil bakalim!")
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
        break

    if tahmin_hakki == 0:
        print(f"Haklarin bitti! Dogru sayi: {gizli_sayi}")