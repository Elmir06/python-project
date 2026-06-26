import json

telebeler = []


def yukle():
    global telebeler

    try:
        with open("telebeler.json", "r") as fayl:
            telebeler = json.load(fayl)
    except FileNotFoundError:
        telebeler = []


def yadda_saxla():
    with open("telebeler.json", "w") as fayl:
        json.dump(telebeler, fayl, indent=4)

    print("Məlumatlar saxlanıldı.")


def telebe_elave_et():
    ad = input("Ad: ")
    bal = int(input("Bal: "))

    telebe = {
        "ad": ad,
        "bal": bal
    }

    telebeler.append(telebe)
    print("Tələbə əlavə olundu.")


def telebeleri_goster():
    if not telebeler:
        print("Heç bir tələbə yoxdur.")
        return

    print("\nTələbələr:")

    for telebe in telebeler:
        print(f"Ad: {telebe['ad']} | Bal: {telebe['bal']}")


def ortalama_hesabla():
    if not telebeler:
        print("Heç bir tələbə yoxdur.")
        return

    cem = 0

    for telebe in telebeler:
        cem += telebe["bal"]

    ortalama = cem / len(telebeler)

    print(f"Ortalama bal: {ortalama}")


def en_yuksek_bal():
    if not telebeler:
        print("Heç bir tələbə yoxdur.")
        return

    en_yuksek = telebeler[0]

    for telebe in telebeler:
        if telebe["bal"] > en_yuksek["bal"]:
            en_yuksek = telebe

    print(f"Ən yüksək bal: {en_yuksek['ad']} - {en_yuksek['bal']}")


yukle()

while True:
    print("\n===== MENYU =====")
    print("1. Tələbə əlavə et")
    print("2. Tələbələri göstər")
    print("3. Ortalama bal")
    print("4. Ən yüksək bal")
    print("5. Məlumatları saxla")
    print("6. Çıxış")

    secim = input("Seçiminizi daxil edin: ")

    if secim == "1":
        telebe_elave_et()

    elif secim == "2":
        telebeleri_goster()

    elif secim == "3":
        ortalama_hesabla()

    elif secim == "4":
        en_yuksek_bal()

    elif secim == "5":
        yadda_saxla()

    elif secim == "6":
        yadda_saxla()
        print("Proqram bağlandı.")
        break

    else:
        print("Yanlış seçim!")