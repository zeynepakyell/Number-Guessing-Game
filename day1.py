import random
gizli_sayi = random.randint(1, 100)

print("Sayi tahmin oyununa hos geldin!")
print("1 ile 100 arasinda bir sayi tuttum, bil bakalim!")

while True:
    tahmin = int(input("Tahminin: "))

    if tahmin < gizli_sayi:
        print("Daha buyuk soyle!")
    elif tahmin > gizli_sayi:
        print("Daha kucuk soyle!")
    else:
        print("Tebrikler, dogru bildin!")
        break