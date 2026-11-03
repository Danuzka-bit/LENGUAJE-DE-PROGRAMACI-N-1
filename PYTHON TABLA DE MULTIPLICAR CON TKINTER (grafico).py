
import tkinter as tk
from tkinter import messagebox

def calcular_tabla():
    try:
        n = int(entrada.get())
        resultado = ""

        for i in range(1, 11):
            resultado += f"{n} x {i} = {n * i}\n"

        etiqueta_resultado.config(text=resultado)

    except ValueError:
        messagebox.showerror("Error", "Ingrese un numero entero")

ventana = tk.Tk()
ventana.title("Tabla de Multiplicar")
ventana.geometry("350x400")

titulo = tk.Label(
    ventana,
    text="TABLA DE MULTIPLICAR",
    font=("Arial", 14, "bold")
)
titulo.pack(pady=10)

tk.Label(ventana, text="Ingrese un numero entero N:").pack()

entrada = tk.Entry(ventana)
entrada.pack(pady=5)

boton = tk.Button(
    ventana,
    text="Calcular Tabla",
    command=calcular_tabla
)
boton.pack(pady=10)

etiqueta_resultado = tk.Label(
    ventana,
    text="",
    font=("Arial", 11),
    justify="left"
)
etiqueta_resultado.pack(pady=10)

ventana.mainloop()
