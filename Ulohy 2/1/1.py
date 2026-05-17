import random

prezentujucich = int(input("Zadajte počet prezentujúcich: "))
tem = int(input("Zadajte počet tém: "))

if tem <= prezentujucich:
    raise ValueError("Nedostatok tem")

poradie = random.sample(range(1, prezentujucich + 1), prezentujucich)
temy = random.sample(range(1, tem + 1), prezentujucich)

# Striedanie párnych/nepárnych
for i in range(1, prezentujucich):
    if temy[i] % 2 == temy[i-1] % 2:
        for j in range(i+1, prezentujucich):
            if temy[j] % 2 != temy[i-1] % 2:
                temy[i], temy[j] = temy[j], temy[i]; break

