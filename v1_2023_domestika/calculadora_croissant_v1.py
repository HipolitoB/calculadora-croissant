"""2023 Domestika Capstone Original ("Una calculadora to' guapa").

Preserved time-capsule copy from Rodrigo Montemayor's "Introduction to
Programming with Python" course on Domestika (2023). Line breaks and
indentation were restored from the Domestika project post while keeping the
original variables, quirks, and eval-based logic intact.
"""

import random as rdm

import customtkinter as ctk

counter = list()
croissant = ""
obtention = 0
recuerdame = 0
disposable = 0


def additem(n):
    global croissant
    global entry

    entry.configure(state="normal")
    croissant += str(n)
    entry.delete(0, 100)
    entry.insert(0, croissant)
    entry.configure(state="disabled")


def equals(*arrr):
    global entry
    global croissant
    global recuerdame

    entry.configure(state="normal")
    try:
        global obtention
        obtention = int(eval(croissant))
        recuerdame = obtention
        entry.delete(0, 100)
        croissant = ""
        entry.insert(0, obtention)
        croissant += str(obtention)
    except:
        croissant = ""
        entry.delete(0, 100)
        entry.insert(0, "INVALID SYNTAX")
        entry.configure(state="disabled")


def deleteall():
    global croissant
    global entry

    entry.configure(state="normal")
    entry.delete(0, 100)
    croissant = ""
    entry.configure(state="disabled")


def nolio():
    global entry
    global croissant

    entry.configure(state="normal")
    entry.delete(0, 100)
    croissant = croissant[:-1]
    entry.insert(0, croissant)
    entry.configure(state="disabled")


def recuerdameporfavor():
    global recuerdame
    global croissant
    global entry

    entry.configure(state="normal")
    if recuerdame == 0:
        pass
    else:
        croissant += str(recuerdame)
        entry.insert(0, croissant)
        entry.configure(state="disabled")


def hoymesientoconsuerte(*myway):
    global croissant
    global entry
    global disposable

    disposable = int(rdm.randint(1, 4))
    if disposable == 4:
        croissant = ""
        entry.configure(state="normal")
        entry.delete(0, 100)
        entry.insert(0, "ESTA MUY CERCA")
        entry.configure(state="disabled")
    if disposable == 3:
        croissant = ""
        entry.configure(state="normal")
        entry.delete(0, 100)
        entry.insert(0, "NOS ESTA ACECHANDO")
        entry.configure(state="disabled")
    if disposable == 2:
        croissant = ""
        entry.configure(state="normal")
        entry.delete(0, 100)
        entry.insert(0, "EL NOS ESTA VIENDO")
        entry.configure(state="disabled")
    if disposable == 1:
        croissant = ""
        entry.configure(state="normal")
        entry.delete(0, 100)
        entry.insert(0, "Muchas gracias por estar aqui :D")
        entry.configure(state="disabled")


if __name__ == "__main__":
    window = ctk.CTk()
    window.geometry("720x540")
    window.resizable(False, False)
    ctk.set_appearance_mode("dark")
    window.title("Calculadora guapa y hermosa. Para: Domestika ")

    entry = ctk.CTkEntry(
        window,
        state="disabled",
        height=70,
        width=480,
        font=("Arial", 30),
        corner_radius=15,
    )
    entry.place(x=30, y=15)

    ctk.CTkButton(window, command=lambda: additem(1), height=80, width=80, text="1", font=("Arial", 35), fg_color="grey").place(x=30, y=100)
    ctk.CTkButton(window, command=lambda: additem(4), height=80, width=80, text="4", font=("Arial", 35), fg_color="grey").place(x=30, y=200)
    ctk.CTkButton(window, command=lambda: additem(7), height=80, width=80, text="7", font=("Arial", 35), fg_color="grey").place(x=30, y=300)
    ctk.CTkButton(window, command=lambda: additem(0), height=80, width=80, text="0", font=("Arial", 35), fg_color="grey").place(x=30, y=400)

    ctk.CTkButton(window, command=lambda: additem(2), height=80, width=80, text="2", font=("Arial", 35), fg_color="grey").place(x=130, y=100)
    ctk.CTkButton(window, command=lambda: additem(5), height=80, width=80, text="5", font=("Arial", 35), fg_color="grey").place(x=130, y=200)
    ctk.CTkButton(window, command=lambda: additem(8), height=80, width=80, text="8", font=("Arial", 35), fg_color="grey").place(x=130, y=300)
    ctk.CTkButton(window, command=lambda: additem("+"), height=80, width=80, text="+", font=("Arial", 35), fg_color="grey").place(x=330, y=400)
    ctk.CTkButton(window, command=equals, height=80, width=80, text="=", font=("Arial", 35), fg_color="orange").place(x=230, y=400)

    ctk.CTkButton(window, command=lambda: additem(3), height=80, width=80, text="3", font=("Arial", 35), fg_color="grey").place(x=230, y=100)
    ctk.CTkButton(window, command=lambda: additem(6), height=80, width=80, text="6", font=("Arial", 35), fg_color="grey").place(x=230, y=200)
    ctk.CTkButton(window, command=lambda: additem(9), height=80, width=80, text="9", font=("Arial", 35), fg_color="grey").place(x=230, y=300)
    ctk.CTkButton(window, command=lambda: deleteall(), height=80, width=80, text="AC", font=("Arial", 35), fg_color="orange").place(x=130, y=400)
    ctk.CTkButton(window, command=lambda: additem("-"), height=80, width=80, text="-", font=("Arial", 35), fg_color="grey").place(x=330, y=300)
    ctk.CTkButton(window, command=lambda: additem("*"), height=80, width=80, text="*", font=("Arial", 35), fg_color="grey").place(x=330, y=200)
    ctk.CTkButton(window, command=lambda: additem("/"), height=80, width=80, text="%", font=("Arial", 35), fg_color="grey").place(x=330, y=100)

    ctk.CTkButton(window, command=nolio, height=80, width=80, text="DEL", font=("Arial", 35), fg_color="orange").place(x=430, y=100)
    ctk.CTkButton(window, command=recuerdameporfavor, height=80, width=80, text="ANS", font=("Arial", 35), fg_color="orange").place(x=430, y=200)
    ctk.CTkButton(window, command=hoymesientoconsuerte, height=80, width=80, text=";)", font=("Arial", 35), fg_color="orange").place(x=430, y=300)

    window.mainloop()
