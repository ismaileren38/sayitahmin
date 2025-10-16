import random
sayı=random.randint(1, 14)
print(sayı)
CEVAP=0
while 3==3:
    tahmin=int(input("sayıyı tahmin et"))
    if sayı==tahmin:
        print("eşit")
        break
    if sayı<tahmin:
        print("büyük")
    if sayı>tahmin:
        print("küçük"),
while 3==3:
    CEVAP=int(input("yeniden oynican mı"))
    if CEVAP==1:
        sayı = random.randint(1, 14)
        print(sayı)
        while 3 == 3:
            tahmin = int(input("sayıyı tahmin et"))
            if sayı == tahmin:
                print("eşit")
                break
            if sayı < tahmin:
                print("büyük")
            if sayı > tahmin:
                print("küçük"),

