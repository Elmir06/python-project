with open("qeyd.txt", "w") as f:
    f.write("Salam Python!\n")
    f.write("Ikinci setir")

with open("qeyd.txt", "r") as f:
    print(f.read())

with open("qeyd.txt", "a") as f:
    f.write("\nYeni setir elave olundu")

with open("qeyd.txt", "r") as f:
    for setir in f:
        print(setir.strip())