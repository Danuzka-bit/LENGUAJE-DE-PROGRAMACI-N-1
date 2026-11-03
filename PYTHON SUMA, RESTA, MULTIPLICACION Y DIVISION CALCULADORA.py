
import tkinter as tk
from tkinter import messagebox

def calcular(operacion):
    try:
        n1 = float(numero1.get())
        n2 = float(numero2.get())

        if operacion == "+":
            resultado = n1 + n2
        elif operacion == "-":
            resultado = n1 - n2
        elif operacion == "*":
            resultado = n1 * n2
        elif operacion == "/":
            if n2 == 0:
                messagebox.showerror("Error ♡", "No se puede dividir entre cero")
                return
            resultado = n1 / n2

        etiqueta_resultado.config(
            text=f"♡ Resultado: {resultado:g} ♡"
        )

    except ValueError:
        messagebox.showerror("Oops! 🎀", "Ingresa dos numeros validos")

ventana = tk.Tk()
ventana.title("♡ Calculadora Coquette ♡")
ventana.geometry("380x480")
ventana.configure(bg="#FFE4EF")
ventana.resizable(False, False)

titulo = tk.Label(
    ventana,
    text="🎀 Mi Calculadora 🎀",
    font=("Georgia", 18, "bold"),
    bg="#FFE4EF",
    fg="#C44569"
)
titulo.pack(pady=20)

tk.Label(
    ventana, text="Primer numero ♡",
    font=("Arial", 12),
    bg="#FFE4EF", fg="#A53860"
).pack()

numero1 = tk.Entry(
    ventana, font=("Arial", 13),
    justify="center", bg="#FFF8FB",
    fg="#C44569", relief="flat"
)
numero1.pack(pady=8, ipady=5)

tk.Label(
    ventana, text="Segundo numero ♡",
    font=("Arial", 12),
    bg="#FFE4EF", fg="#A53860"
).pack()

numero2 = tk.Entry(
    ventana, font=("Arial", 13),
    justify="center", bg="#FFF8FB",
    fg="#C44569", relief="flat"
)
numero2.pack(pady=8, ipady=5)

tk.Label(
    ventana, text="Elige una operacion",
    font=("Georgia", 12, "bold"),
    bg="#FFE4EF", fg="#C44569"
).pack(pady=12)

marco = tk.Frame(ventana, bg="#FFE4EF")
marco.pack()

botones = [
    ("＋ Suma", "+"),
    ("－ Resta", "-"),
    ("× Multiplicar", "*"),
    ("÷ Dividir", "/")
]

for texto, operacion in botones:
    tk.Button(
        marco,
        text=texto,
        command=lambda op=operacion: calcular(op),
        font=("Arial", 11, "bold"),
        bg="#F48FB1",
        fg="white",
        activebackground="#E75480",
        activeforeground="white",
        relief="flat",
        cursor="hand2",
        width=14
    ).pack(pady=5)

etiqueta_resultado = tk.Label(
    ventana,
    text="♡ Resultado: ... ♡",
    font=("Georgia", 13, "bold"),
    bg="#FFF8FB",
    fg="#C44569",
    padx=10,
    pady=12
)
etiqueta_resultado.pack(pady=18)

tk.Label(
    ventana, text="Hecho con amor ♡",
    font=("Georgia", 10, "italic"),
    bg="#FFE4EF", fg="#D46A8C"
).pack()

ventana.mainloop()
