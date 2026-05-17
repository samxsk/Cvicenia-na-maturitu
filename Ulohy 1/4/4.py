import string

prevod = {}

velke = string.ascii_uppercase

prevod[" "] = "0"
k = 0
l = 0
for pismeno in velke:
    if k % 3 == 0:
        l += 1
        prevod[pismeno] = f"{l}{l}{l}"
    elif k % 3 == 1:
        prevod[pismeno] = f"{l}{l}"
    elif k % 3 == 2:
        prevod[pismeno] = f"{l}"
    k += 1

veta = input("Zadaj nejaku vetu: ").upper()

pocetnost = {str(i): 0 for i in range(0, 10)}
nova = []
for i in veta:
    nova.append(prevod[i])
    pocetnost[prevod[i][0]] = pocetnost.get(prevod[i][0], 0) + 1

nova_veta = " ".join(nova)
print(f"Zakodovany text: {nova_veta}")

for i, j in sorted(pocetnost.items(), key=lambda x: x[1], reverse=True):
    print(f"Bunka {i} bola pouzita {j}-krat.")