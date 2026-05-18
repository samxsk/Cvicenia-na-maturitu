import random

with open("slova.txt") as file:
    riadky = [riadok.strip() for riadok in file]

if not riadky:
    raise ValueError("Prazdny subor")

for i, riadok in enumerate(riadky):
    if len(riadok.split()) > 1:
        raise ValueError(f"Riadok {i+1} ma viac ako jedno slovo")


def obesenec(k=10):
    nahodneS = random.choice(riadky)
    dlzka = len(nahodneS)

    print("_" * dlzka)

    pismena = []
    for i in range(k):
        pismeno = input("Zadaj pismeno: ")
        if len(pismeno) > 1:
            print("Zadal si viac ako jedno pismeno")
            continue
        for j in nahodneS:
            if j == pismeno:
                print(j, end="")
                pismena.append(j)
            elif j in pismena:
                print(j, end="")
            else:
                print("_", end="")
        print()
        if len(pismena) == dlzka:
            print("Vyhral si!")
            return
    print("Prehral si")
    return

obesenec()