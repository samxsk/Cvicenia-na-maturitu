with open("sklenik.txt", "r") as file:
    riadky = [riadok.strip() for riadok in file]

r = len(riadky)
s = len(riadky[0].split())

print(f"Pocet riadok: {len(riadky)}")
print(f"Pocet stlpcov: {s}")

vsetky = []
mx, mn = 0, 10000
for riadok in range(r):
    udaje = list(map(int, riadky[riadok].split()))
    for stlpec in range(s):
        if udaje[stlpec] > mx:
            mx = udaje[stlpec]
            i_mx = (riadok+1, stlpec+1)
        if udaje[stlpec] < mn:
            mn = udaje[stlpec]
            i_mn = (riadok+1, stlpec+1)

        vsetky.append(udaje[stlpec])

print(f"Maximum: {mx} (riadok {i_mx[0]}, stlpec {i_mx[1]})")
print(f"Minimum: {mn} (riadok {i_mn[0]}, stlpec {i_mn[1]})")

priemer = round(sum(vsetky) / len(vsetky), 2)
print(f"Priemer: {priemer}")

prah = int(input("Zadaj prah: "))

nad, pod, nad_prahom = 0, 0, 0

for cislo in vsetky:
    if cislo > priemer:
        nad += 1
    if cislo < priemer:
        pod += 1
    if cislo > prah:
        nad_prahom += 1

print(f"Nad priemerom: {nad}")
print(f"Pod priemerom: {pod}")
print(f"Nad prahom: {nad_prahom}")