import tkinter as tk

sirka = 500
vyska = 800

window = tk.Tk()

label = tk.Label(window, text="GreenBot!", font=("Arial", 20, "bold"))
label.pack()

canvas = tk.Canvas(window, width=sirka, height=vyska, bg="grey")
canvas.pack(padx=20, pady=20)

entry = tk.Entry(window, width=50, highlightthickness=2, highlightbackground="black")
entry.pack(padx=20, pady=20)

x, y, smer = sirka//2, vyska//2, 0
canvas.create_oval(x-5, y-5, x+5, y+5, fill="red", tags="bodka")
canvas.create_line(x, y, x, y-10, fill="red", width=3, tags="sipka")




def vykonaj(*_):
    global x, y, smer
    vstup = entry.get()
    sipec = {
        0: (x, y, x, y-10),
        1: (x, y, x+10, y),
        2: (x, y, x, y+10),
        3: (x, y, x-10, y),
    }
    if vstup == "vpravo":
        smer = (smer + 1) % 4
        canvas.delete("sipka")
        canvas.create_line(sipec[smer][0], sipec[smer][1], sipec[smer][2], sipec[smer][3], fill="red", width=3, tags="sipka")
    elif vstup == "vlavo":
        smer = (smer - 1) % 4
        canvas.delete("sipka")
        canvas.create_line(sipec[smer][0], sipec[smer][1], sipec[smer][2], sipec[smer][3], fill="red", width=3, tags="sipka")
    elif vstup[:5] == "sadit":
        prikaz = vstup.strip().split()
        if len(prikaz) == 2:
            a, hodnota = prikaz
            hodnota = int(hodnota)
            posun = {
                0: (0, -hodnota),
                1: (hodnota, 0),
                2: (0, hodnota),
                3: (-hodnota, 0)
            }
            canvas.delete("bodka")
            canvas.delete("sipka")

            nove_x, nove_y = x + posun[smer][0], y + posun[smer][1]
            canvas.create_line(x, y, nove_x, nove_y, width=5, fill="green")
            canvas.create_oval(nove_x-5, nove_y-5, nove_x+5, nove_y+5, fill="red", tags="bodka")
            sipec = {
                0: (nove_x, nove_y, nove_x, nove_y-10),
                1: (nove_x, nove_y, nove_x+10, nove_y),
                2: (nove_x, nove_y, nove_x, nove_y+10),
                3: (nove_x, nove_y, nove_x-10, nove_y),
            }
            canvas.create_line(sipec[smer][0], sipec[smer][1], sipec[smer][2], sipec[smer][3], fill="red", width=3, tags="sipka")

            x, y = nove_x, nove_y
    entry.delete(0, "end")

button = tk.Button(window, text="Vykonaj", width=20, bg="green", command=vykonaj)
button.pack(padx=20, pady=20)

medzernik = window.bind("<Return>", vykonaj)


window.mainloop()