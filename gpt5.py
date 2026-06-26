reqemler = []

for i in range(5):
    try:
        x = float(input(f"{i+1}-ci reqem: "))
        reqemler.append(x)
    except ValueError:
        print("Reqem deyil, 0 elave edildi.")
        reqemler.append(0)

cem = sum(reqemler)

print(f"Cem: {cem}")
print(f"Ortalama: {cem/len(reqemler):.2f}")
print(f"En boyuk reqem: {max(reqemler)}")
print(f"En kicik reqem: {min(reqemler)}")