import json

def topla(a, b): return a + b
def cixma(a, b): return a - b
def vurma(a, b): return a * b
def bolme(a, b):
    if b == 0:
        return "Sifira bolme olmaz!"
    return a / b

tarixce = []

while True:
    try:
        a = float(input("1-ci reqem: "))
        emeliyyat = input("Emeliyyat (+,-,*,/): ")
        b = float(input("2-ci reqem: "))
    except ValueError:
        print("Reqem daxil edin!")
        continue
    if emeliyyat == "+":
        netice = topla(a, b)
    elif emeliyyat == "-":
        netice = cixma(a, b)
    elif emeliyyat == "*":
        netice = vurma(a, b)
    elif emeliyyat == "/":
        netice = bolme(a, b)
    else: 
        print("Bilinmeyen emeliyyat")
        continue

    print(netice)

    tarixce.append({
        "a": a,
        "emeliyyat": emeliyyat,
        "b": b,
        "netice": netice
    })
        
    if input("Davam? (h/y): ") != "h": break

with open("tarixce.json", "w") as fayl:
    json.dump(tarixce, fayl, indent=4)

import os

print(os.path.abspath("tarixce.json"))