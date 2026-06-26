import random

while True:
    gizli_say = random.randint(1,100)
    cehd = 0

    while True:
        try:
            texmin = int(input("Reqem texmin edin (1, 100): "))
        except ValueError:
            print("Reqem olmalidi!")
            continue

        if 1 > texmin or texmin > 100:
            print("1 ile 100 araliginda olsun!")
            continue

        cehd += 1

        if gizli_say > texmin:
            print("Boyukdur!")
        elif gizli_say < texmin:
            print("Kicikdir!")
        else:
            print(f"Duz Tapdin! {cehd}ci cehdde.")
            print(f"Gizli reqem {gizli_say} idi!")
            break

        if cehd == 5:
            print("Cehd sayiniz bitdi!")
            print(f"Gizli reqem {gizli_say} idi!")
            break

    cavab = input("Yeniden oynamaq isteyirsen? (beli/xeyr): ")
    if cavab == "xeyr":
        break