import tkinter as tk
import random

SIRKA = 800
VYSKA = 600
BUNKA = 20
RYCHLOST = 120

STLPCE = SIRKA // BUNKA
RIADKY = VYSKA // BUNKA

window = tk.Tk()
window.title("Snake")

canvas = tk.Canvas(window, width=SIRKA, height=VYSKA, bg="black")
canvas.pack()

smer = (0, -1)
had = [(STLPCE // 2, RIADKY // 2)]
skore = 0
bezi = True


def nove_jedlo():
    while True:
        pos = (random.randint(0, STLPCE - 1), random.randint(0, RIADKY - 1))
        if pos not in had:
            return pos


jedlo = nove_jedlo()


def kresli():
    canvas.delete("all")
    fx, fy = jedlo
    canvas.create_oval(
        fx * BUNKA + 3, fy * BUNKA + 3,
        fx * BUNKA + BUNKA - 3, fy * BUNKA + BUNKA - 3,
        fill="red", outline=""
    )
    for i, (hx, hy) in enumerate(had):
        farba = "#00ff44" if i == 0 else "#00aa22"
        canvas.create_rectangle(
            hx * BUNKA + 1, hy * BUNKA + 1,
            hx * BUNKA + BUNKA - 1, hy * BUNKA + BUNKA - 1,
            fill=farba, outline=""
        )
    canvas.create_text(10, 10, text=f"Skóre: {skore}", anchor="nw", fill="white", font=("Arial", 14))


def pohyb():
    global had, jedlo, skore, bezi
    if not bezi:
        return

    hx, hy = had[0]
    dx, dy = smer
    nova_hlava = (hx + dx, hy + dy)

    if not (0 <= nova_hlava[0] < STLPCE and 0 <= nova_hlava[1] < RIADKY):
        game_over()
        return

    if nova_hlava in had:
        game_over()
        return

    had.insert(0, nova_hlava)

    if nova_hlava == jedlo:
        skore += 1
        jedlo = nove_jedlo()
    else:
        had.pop()

    kresli()
    window.after(RYCHLOST, pohyb)


def game_over():
    global bezi
    bezi = False
    kresli()
    canvas.create_text(SIRKA // 2, VYSKA // 2 - 20, text="GAME OVER", fill="red", font=("Arial", 48, "bold"))
    canvas.create_text(SIRKA // 2, VYSKA // 2 + 40, text=f"Skóre: {skore}", fill="white", font=("Arial", 22))
    canvas.create_text(SIRKA // 2, VYSKA // 2 + 80, text="Stlač R pre reštart", fill="gray", font=("Arial", 14))


def restart(_=None):
    global had, jedlo, skore, smer, bezi
    smer = (1, 0)
    had = [(STLPCE // 2, RIADKY // 2)]
    jedlo = nove_jedlo()
    skore = 0
    bezi = True
    pohyb()


opacne = {(0, -1): (0, 1), (0, 1): (0, -1), (1, 0): (-1, 0), (-1, 0): (1, 0)}


def zmen_smer(novy):
    global smer
    if novy != opacne[smer]:
        smer = novy


window.bind("<Up>",    lambda _: zmen_smer((0, -1)))
window.bind("<Right>", lambda _: zmen_smer((1, 0)))
window.bind("<Down>",  lambda _: zmen_smer((0, 1)))
window.bind("<Left>",  lambda _: zmen_smer((-1, 0)))
window.bind("<r>", restart)
window.bind("<R>", restart)

pohyb()
window.mainloop()
