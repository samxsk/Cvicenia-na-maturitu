import random
import string

with open("dobrovolnici.txt", "r") as file:
    riadky = [riadok.strip() for riadok in file]

platne = []
np = 0

with open("neplatne.txt", "w") as neplatne:
    for riadok in riadky:
        if len(riadok.split()) < 2:
            neplatne.write(f"{riadok}\n")
            np += 1
        else:
            platne.append(riadok)

print(f"Pocet vsetkych riadkov: {len(riadky)}")
print(f"Pocet platnych riadkov: {len(platne)}")
print(f"Pocet neplatnych riadkov: {np}")

def generuj_pin():
    return random.randint(100000, 999999)

def generuj_heslo():
    pismena = string.ascii_letters
    cisla = string.digits
    vsetky = pismena + cisla + "#$%&+"
    return "".join([random.choice(vsetky) for i in range(12)])

zaznamy = []
pocetnost = {}
for i, riadok in enumerate(platne):
    meno, *_, priezvisko = riadok.split()

    if meno[-1] != ".":
        id = f"{priezvisko.lower()}.{meno.lower()}"
    else:
        id = f"{priezvisko.lower()}.{_[0].lower()}"

    pocetnost[id] = pocetnost.get(id, 0) + 1
    zaznamy.append({"ID": id if pocetnost[id] == 1 else f"{id}{pocetnost[id]}"})
    zaznamy[i]["PIN"] = generuj_pin()
    zaznamy[i]["heslo"] = generuj_heslo()
    zaznamy[i]["povodny"] = riadok

with open("registracia.csv", "w") as reg:
    for zaznam in zaznamy:
        reg.write(f"{zaznam["ID"]};{zaznam["PIN"]};{zaznam["heslo"]};{zaznam["povodny"]}\n")