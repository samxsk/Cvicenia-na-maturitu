import random
import string

with open("log.txt", "r") as file:
    riadky = [riadok.strip() for riadok in file]

male = string.ascii_lowercase
with open("log_maskovany.txt", "w") as mask:
    for riadok in riadky:
        posun = random.randint(1, 26)
        pismeno = chr(96 + posun)

        novy = [pismeno]
        for i in riadok:
            if i in male:
                cislo = ord(i) + posun
                if cislo < 123:
                    novy.append(chr(cislo))
                else:
                    novy.append(chr(cislo - 26))
            else:
                novy.append(i)
        maskovany_riadok = "".join(novy)
        print(maskovany_riadok)
        mask.write(f"{maskovany_riadok}\n")