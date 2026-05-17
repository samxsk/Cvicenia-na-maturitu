with open("elevation_map.txt", "r") as file:
    vyska, sirka = map(int, file.readline().strip().split())
    riadky = [riadok.strip() for riadok in file]

print(f"Rozlíšenie mapy: {vyska} x {sirka}")
vsetky = "".join(riadky)
pocet = int(len(vsetky) / 3) if len(vsetky) % 3 == 0 else "Chyba"
print(f"Celkový počet výškových bodov: {pocet}")

NW = int(riadky[0][:3], 16)
NE = int(riadky[0][-3:], 16)
SW = int(riadky[-1][:3], 16)
SE = int(riadky[-1][-3:], 16)

print(f"""
Rohy:
(0,0): {NW} m
(0,{sirka-1}): {NE} m
({vyska-1},0): {SW} m
({vyska-1},{sirka-1}): {SE} m
""")

vysky = []
for i in range(0, len(vsetky), 3):
    vysky.append(int(vsetky[i:i+3], 16))

mx = max(vysky)
mn = min(vysky)
vysoke = len(list(filter(lambda x: x >= int("c00", 16), vysky)))


print(f"Najvyšší vrchol: {mx} m")
print(f"Najnižšie údolie: {mn} m")
print(f"Body vo vysokej nadmorskej výške: {vysoke}")

pocty = {}
for i in range(0, 4095, 256):
    pocty[f"{i}-{i+255}"] = len(list(filter(lambda x: x >= i and x <= i+255, vysky)))

with open("elevation_summary.txt", "w") as summary:
    for key, value in pocty.items():
        summary.write(f"{key}: {value}\n")

for i, h in enumerate(vysky):
    if i % sirka == 0:
        print()
    if h <= 1000:
        print(" ", end="")
    elif h >= 1001 and h <= 2000:
        print(".", end="")
    elif h >= 2001 and h <= 3000:
        print("-", end="")
    elif h >= 3001:
        print("#", end="")
