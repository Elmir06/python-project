from colorama import Fore, init

init()


class Kitab:
    def __init__(self, ad, muellif, il):
        self.ad = ad
        self.muellif = muellif
        self.il = il

    def goster(self):
        print(Fore.CYAN + f"{self.ad} - {self.muellif} ({self.il})")

kitablar = []

def kitab_elave_et():
    ad = input("Kitabin adi: ")
    muellif = input("Muellif: ")
    try:
        il = int(input("Il: "))
    except ValueError:
        print(Fore.RED + "Ili reqemle daxil edin.")
        return
        
    yeni_kitab = Kitab(ad, muellif, il)
    kitablar.append(yeni_kitab)
    print(Fore.GREEN + "Kitab elave edildi.")

def kitablara_bax():
    if not kitablar:
        print(Fore.RED + "Hele kitab yoxdur.")
        return
    for kitab in kitablar:
        kitab.goster()

def kitab_axtar():
    axtarilan = input("Kitab adi: ")
    for kitab in kitablar:
       if axtarilan.lower() in kitab.ad.lower():
           kitab.goster()
           return
    print(Fore.RED + "Kitab tapilmadi.")

def en_yeni_kitabi_goster():
    if not kitablar:
        print(Fore.RED + "Hele kitab yoxdur.")
        return
    en_yeni = max(kitablar, key=lambda k: k.il)
    en_yeni.goster()

def kitab_sil():
    silinecek = input("Silinecek kitabin adi: ")

    for kitab in kitablar:
        if silinecek.lower() in kitab.ad.lower():
            kitablar.remove(kitab)
            print(Fore.GREEN + "Kitab silindi.")
            return
        
    print(Fore.RED + "Kitab tapilmadi.")

while True:
    print(Fore.YELLOW + "\n1. Kitab elave et")
    print(Fore.YELLOW + "2. Kitablara bax")
    print(Fore.YELLOW + "3. Kitab axtar")
    print(Fore.YELLOW + "4. En yeni kitabi goster")
    print(Fore.YELLOW + "5. Kitab sil")
    print("6. Cixis")

    secim = input("Secim: ")

    if secim == "1":
        kitab_elave_et()
    elif secim == "2":
        kitablara_bax()
    elif secim == "3":
        kitab_axtar()
    elif secim == "4":
        en_yeni_kitabi_goster()
    elif secim == "5":
        kitab_sil()
    elif secim == "6":
        print(Fore.BLUE + "Cixilir...")
        break
    else:
        print(Fore.RED + "Yanlis secim!")