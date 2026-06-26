from colorama import Fore, init

init()


class Telebe:
    def __init__(self, ad, qiymetler):
        self.ad = ad
        self.qiymetler = qiymetler

    def goster(self):
        print(Fore.CYAN + f"{self.ad}: {self.qiymetler}")

    def ortalama(self):
        if not self.qiymetler:
            return 0
        return sum(self.qiymetler)/len(self.qiymetler)
    
telebeler = []

def telebe_elave_et():
    ad = input("Ad: ")
    qiymetler_str = input("Qiymetler: (bosluqla ayirin) ")
    try:
        qiymetler = [float(q) for q in qiymetler_str.split()]
    except ValueError:
        print(Fore.RED + "Qiymetleri reqemle daxil edin.")
        return
    
    yeni_telebe = Telebe(ad, qiymetler)
    telebeler.append(yeni_telebe)
    print(Fore.GREEN + "Telebe elave edildi.")

def telebelere_bax():
    if not telebeler:
        print(Fore.RED + "Hele telebe yoxdur.")
        return
    for telebe in telebeler:
        telebe.goster()

def ortalamani_goster():
    axtarilan = input("Telebe adi: ")
    for telebe in telebeler:
        if axtarilan.lower() in telebe.ad.lower():
            print(Fore.CYAN + f"{telebe.ad} - Ortalama: {telebe.ortalama():.2f}")
            return
    print(Fore.RED + "Telebe tapilmadi.")

def en_yaxsi_telebeni_goster():
    if not telebeler:
        print(Fore.RED + "Hele telebe yoxdur.")
        return
    en_yaxsi = max(telebeler, key=lambda k: k.ortalama())
    print(Fore.CYAN + f"En yaxsi telebe: {en_yaxsi.ad} - Ortalama: {en_yaxsi.ortalama():.2f}")

while True:
    print(Fore.YELLOW + "\n1. Telebe elave et")
    print(Fore.YELLOW + "2. Telebeleri goster")
    print(Fore.YELLOW + "3. Ortalamani goster")
    print(Fore.YELLOW + "4. En yaxsi telebeni goster")
    print("5. Cixis")

    secim = input("Secim: ")

    if secim == "1":
        telebe_elave_et()
    elif secim == "2":
        telebelere_bax()
    elif secim =="3":
        ortalamani_goster()
    elif secim =="4":
        en_yaxsi_telebeni_goster()
    elif secim == "5":
        print(Fore.BLUE + "Cixilir...")
        break
    else:
        print(Fore.RED + "Yanlis secim!")