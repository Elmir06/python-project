kontaktlar = {}

def elave_et(ad, nomre):
    kontaktlar[ad] = nomre

def hamisini_goster():
    for ad, nomre in kontaktlar.items():
        print(f"{ad}: {nomre}")

def yoxla(ad):
    if ad in kontaktlar:
        print(f"{ad}: {kontaktlar[ad]}")
    else:
        print("Tapilmadi")

elave_et("Elmir", "50-821-86-99")
elave_et("Messi", "50-555-55-55")

hamisini_goster()

yoxla("Elmir")
yoxla("Trump")