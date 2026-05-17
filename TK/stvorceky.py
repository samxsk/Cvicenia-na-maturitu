import tkinter as tk
import random

pismena = "ABCDEFGHIJKL"
pocet = len(pismena)

sirka = 80
vyska = 80
medzera = 20

canvas_width = pocet * sirka + pocet * medzera + medzera
canvas_height = vyska + 2 * medzera

window = tk.Tk()
canvas = tk.Canvas(window, width=canvas_width, height=canvas_height)
canvas.pack()


vyherne = random.choice(pismena)
print(vyherne)

x, y = medzera, medzera
for i in pismena:
    tag = "winner" if i == vyherne else "nn"

    canvas.create_rectangle(x, y, x+sirka, y+sirka, fill="green", tags=tag)
    canvas.create_text((x + x+sirka)//2, (y + y+vyska)//2, text=i, font=("Arial", 20, "bold"), fill="white")
    x += sirka + medzera

def klik(_):
    tagy = canvas.gettags("current")
    if "winner" in tagy:
        canvas.delete("all")
        canvas.create_text(canvas_width//2, canvas_height//2, text="Vyhral si!", font=("Arial", 50, "bold"))
    else:
        canvas.itemconfig("current", fill="red")


canvas.tag_bind("winner", "<Button-1>", klik)
canvas.tag_bind("nn", "<Button-1>", klik)

window.mainloop()