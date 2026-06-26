import json

melumat = {"ad": "Elmir", "yas": "20", "olke": "Isvecre", "hobbiler": ["XDslock", "PiTYsLim"]}
with open("melumat.json", "w") as f:
    json.dump(melumat, f, ensure_ascii=False, indent=2)

with open("melumat.json", "r") as f:
   oxumaq = json.load(f)
   print(oxumaq["ad"])
   print(oxumaq["hobbiler"])

yeni_metn = json.dumps(melumat)
geri_cevir = json.loads(yeni_metn)
print(type(yeni_metn))
print(type(geri_cevir))