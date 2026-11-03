
import tkinter as tk
from tkinter import messagebox

def calcular_tabla():
    try:
        n = int(entrada.get())
        resultado = ""

        for i in range(1, 11):
            resultado += f"  ♡  {n} x {i} = {n * i}\n"

        etiqueta_resultado.config(text=resultado)

    except ValueError:
        messagebox.showerror(
            "Oops! ♡",
            "Ingresa un numero entero, por favor 🎀"
        )

ventana = tk.Tk()
ventana.title("♡ Tabla de Multiplicar ♡")
ventana.geometry("420x550")
ventana.configure(bg="#FFE4EF")
ventana.resizable(False, False)

# Titulo
titulo = tk.Label(
    ventana,
    text="୨୧ Tabla de Multiplicar ୨୧",
    font=("Georgia", 17, "bold"),
    bg="#FFE4EF",
    fg="#C44569"
)
titulo.pack(pady=25)

# Decoracion
decoracion = tk.Label(
    ventana,
    text="🎀 ♡ 🎀",
    font=("Arial", 18),
    bg="#FFE4EF"
)
decoracion.pack()

# Instruccion
tk.Label(
    ventana,
    text="Ingresa un numero entero N:",
    font=("Georgia", 12),
    bg="#FFE4EF",
    fg="#A53860"
).pack(pady=12)

# Entrada
entrada = tk.Entry(
    ventana,
    font=("Arial", 15),
    justify="center",
    bg="#FFF8FB",
    fg="#C44569",
    relief="flat",
    highlightthickness=2,
    highlightbackground="#F4A6C1",
    highlightcolor="#E75480"
)
entrada.pack(ipady=8, padx=40, fill="x")

# Boton
boton = tk.Button(
    ventana,
    text="♡ Calcular tabla ♡",
    command=calcular_tabla,
    font=("Georgia", 12, "bold"),
    bg="#F48FB1",
    fg="white",
    activebackground="#E75480",
    activeforeground="white",
    relief="flat",
    cursor="hand2"
)
boton.pack(pady=20, ipadx=15, ipady=7)

# Resultado
tk.Label(
    ventana,
    text="୨୧ Resultado ୨୧",
    font=("Georgia", 13, "bold"),
    bg="#FFE4EF",
    fg="#C44569"
).pack(pady=5)

etiqueta_resultado = tk.Label(
    ventana,
    text="",
    font=("Courier New", 12, "bold"),
    bg="#FFF8FB",
    fg="#C44569",
    justify="left",
    anchor="w",
    padx=25,
    pady=10,
    relief="groove",
    bd=2,
    highlightbackground="#F4A6C1"
)
etiqueta_resultado.pack(padx=55, fill="both", expand=True, pady=5)

# Pie decorativo
tk.Label(
    ventana,
    text="Hecho con amor ♡",
    font=("Georgia", 10, "italic"),
    bg="#FFE4EF",
    fg="#D46A8C"
).pack(pady=12)

ventana.mainloop()
