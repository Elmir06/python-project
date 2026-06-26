def qeyd_elave_et(metn):
    with open("qeydler.txt", "a") as f:
        f.write(metn + "\n")

def qeydleri_oxu():
    try:
        with open("qeydler.txt", "r") as f:
            print(f.read())
    except FileNotFoundError:
        print("Hele qeyd yoxdur")

qeyd_elave_et("Salam Elmir bey")
qeyd_elave_et("Bu gun biznes 1M a catib")
qeydleri_oxu()