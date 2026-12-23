import tkinter as tk
from tkinter import ttk, messagebox

# ================== COLORES PASTEL ==================
FONDO = "#FFF5FA"
ROSA = "#F8C9DF"
LILA = "#DCCBFF"
CELESTE = "#C8E9FF"
AMARILLO = "#FFF0B8"
VERDE = "#CDEED5"
MORADO = "#9472C8"
TEXTO = "#70558C"
BLANCO = "#FFFFFF"

COLORES_DISCOS = [
    "#FFB7D5",
    "#CDB8FF",
    "#AEE4FF",
    "#FFE39A",
    "#BDECC8",
    "#FFCFB5"
]

# ================== VENTANA ==================
ventana = tk.Tk()
ventana.title("Torres de Hanói ♡")
ventana.geometry("1050x800")
ventana.configure(bg=FONDO)

# ================== VARIABLES ==================
n = 3
movimientos = []
paso = 0
estados = []

torres = {
    "A": [],
    "B": [],
    "C": []
}

# ================== ALGORITMO RECURSIVO ==================
def Hanoi(n, A, B, C):
    if n == 1:
        movimientos.append((1, A, C))
    else:
        Hanoi(n - 1, A, C, B)
        movimientos.append((n, A, C))
        Hanoi(n - 1, B, A, C)

# ================== GUARDAR ESTADOS ==================
def generar_estados():
    global estados

    estados = []

    copia = {
        "A": list(range(n, 0, -1)),
        "B": [],
        "C": []
    }

    estados.append({
        "A": copia["A"].copy(),
        "B": copia["B"].copy(),
        "C": copia["C"].copy()
    })

    for disco, origen, destino in movimientos:
        copia[origen].remove(disco)
        copia[destino].append(disco)

        estados.append({
            "A": copia["A"].copy(),
            "B": copia["B"].copy(),
            "C": copia["C"].copy()
        })

# ================== DIBUJAR TORRES ==================
def dibujar_torres():
    canvas.delete("all")

    # Fondo del dibujo
    canvas.create_rectangle(
        0, 0, 950, 360,
        fill="#FFFBFE",
        outline=""
    )

    posiciones = {
        "A": 180,
        "B": 475,
        "C": 770
    }

    # Base
    canvas.create_rectangle(
        70, 300, 880, 315,
        fill="#D9C7F1",
        outline=""
    )

    for letra, x in posiciones.items():

        # Varilla
        canvas.create_rectangle(
            x - 6, 100, x + 6, 300,
            fill="#BBA1DF",
            outline=""
        )

        # Nombre de torre
        canvas.create_oval(
            x - 27, 325, x + 27, 375,
            fill="#E9DDFB",
            outline="#D2BFF0",
            width=2
        )

        canvas.create_text(
            x, 350,
            text=letra,
            font=("Arial", 15, "bold"),
            fill=MORADO
        )

        # Discos
        for nivel, disco in enumerate(torres[letra]):

            y = 295 - nivel * 32
            ancho = 50 + disco * 28

            color = COLORES_DISCOS[(disco - 1) % len(COLORES_DISCOS)]

            canvas.create_rectangle(
                x - ancho / 2,
                y - 28,
                x + ancho / 2,
                y,
                fill=color,
                outline="#FFFFFF",
                width=2
            )

            canvas.create_text(
                x, y - 14,
                text=str(disco),
                font=("Arial", 12, "bold"),
                fill=TEXTO
            )

# ================== TABLA DE ESCRITORIO ==================
def actualizar_tabla():
    tabla.delete(*tabla.get_children())

    # Estado inicial
    tabla.insert(
        "",
        "end",
        values=(
            0,
            "Inicio",
            mostrar_torre(estados[0]["A"]),
            mostrar_torre(estados[0]["B"]),
            mostrar_torre(estados[0]["C"])
        )
    )

    # Mostrar hasta el movimiento actual
    for i in range(paso):

        disco, origen, destino = movimientos[i]

        tabla.insert(
            "",
            "end",
            values=(
                i + 1,
                f"Disco {disco}: {origen} → {destino}",
                mostrar_torre(estados[i + 1]["A"]),
                mostrar_torre(estados[i + 1]["B"]),
                mostrar_torre(estados[i + 1]["C"])
            )
        )

    # Seleccionar la última fila
    filas = tabla.get_children()
    if filas:
        tabla.see(filas[-1])

def mostrar_torre(lista):
    if not lista:
        return "—"

    return ", ".join(str(x) for x in reversed(lista))

# ================== SIGUIENTE MOVIMIENTO ==================
def siguiente():
    global paso, torres

    if paso >= len(movimientos):
        messagebox.showinfo(
            "¡Muy bien! 🌸",
            "Todos los discos llegaron a la torre C."
        )
        return

    paso += 1

    torres = {
        "A": estados[paso]["A"].copy(),
        "B": estados[paso]["B"].copy(),
        "C": estados[paso]["C"].copy()
    }

    dibujar_torres()
    actualizar_tabla()

    etiqueta_movimiento.config(
        text=f"Movimiento {paso} de {len(movimientos)}"
    )

# ================== MOVIMIENTO ANTERIOR ==================
def anterior():
    global paso, torres

    if paso <= 0:
        return

    paso -= 1

    torres = {
        "A": estados[paso]["A"].copy(),
        "B": estados[paso]["B"].copy(),
        "C": estados[paso]["C"].copy()
    }

    dibujar_torres()
    actualizar_tabla()

    etiqueta_movimiento.config(
        text=f"Movimiento {paso} de {len(movimientos)}"
    )

# ================== MOVER DISCO MANUALMENTE ==================
def mover_manual():
    origen = combo_origen.get()
    destino = combo_destino.get()

    if origen == destino:
        messagebox.showwarning(
            "Atención",
            "Selecciona dos torres diferentes."
        )
        return

    if not torres[origen]:
        messagebox.showwarning(
            "Atención",
            f"La torre {origen} está vacía."
        )
        return

    disco = torres[origen][-1]

    if torres[destino] and torres[destino][-1] < disco:
        messagebox.showwarning(
            "Movimiento incorrecto",
            "No puedes colocar un disco grande encima de uno pequeño."
        )
        return

    torres[origen].pop()
    torres[destino].append(disco)

    dibujar_torres()

    messagebox.showinfo(
        "Movimiento realizado",
        f"Moviste el disco {disco} de {origen} a {destino}."
    )

# ================== REINICIAR ==================
def reiniciar():
    global paso, torres

    paso = 0

    torres = {
        "A": list(range(n, 0, -1)),
        "B": [],
        "C": []
    }

    dibujar_torres()
    actualizar_tabla()

    etiqueta_movimiento.config(
        text=f"Movimiento 0 de {len(movimientos)}"
    )

# ================== INICIAR JUEGO ==================
def iniciar():
    global n, movimientos, paso, torres

    try:
        n = int(entrada.get())

        if n < 1 or n > 6:
            messagebox.showwarning(
                "Cantidad de discos",
                "Ingresa entre 1 y 6 discos."
            )
            return

    except ValueError:
        messagebox.showerror(
            "Error",
            "Debes ingresar un número entero."
        )
        return

    paso = 0
    movimientos = []

    # Llamada recursiva
    Hanoi(n, "A", "B", "C")

    # Estado inicial
    torres = {
        "A": list(range(n, 0, -1)),
        "B": [],
        "C": []
    }

    generar_estados()
    dibujar_torres()
    actualizar_tabla()

    etiqueta_movimiento.config(
        text=f"Movimiento 0 de {len(movimientos)}"
    )

# ================== TITULO ==================
tk.Label(
    ventana,
    text="🌸 TORRES DE HANÓI 🌸",
    font=("Arial", 24, "bold"),
    bg=FONDO,
    fg=MORADO
).pack(pady=10)

tk.Label(
    ventana,
    text="¡Mueve los discos y resuelve el desafío!",
    font=("Arial", 12),
    bg=FONDO,
    fg=TEXTO
).pack()

# ================== CONTROLES ==================
frame_controles = tk.Frame(ventana, bg=FONDO)
frame_controles.pack(pady=12)

tk.Label(
    frame_controles,
    text="Discos:",
    font=("Arial", 11, "bold"),
    bg=FONDO,
    fg=TEXTO
).grid(row=0, column=0, padx=5)

entrada = tk.Entry(
    frame_controles,
    width=5,
    justify="center",
    font=("Arial", 12)
)
entrada.grid(row=0, column=1, padx=5)
entrada.insert(0, "3")

tk.Button(
    frame_controles,
    text="🌷 Iniciar",
    bg=ROSA,
    fg=TEXTO,
    font=("Arial", 10, "bold"),
    relief="flat",
    padx=10,
    pady=6,
    command=iniciar
).grid(row=0, column=2, padx=5)

tk.Button(
    frame_controles,
    text="◀ Anterior",
    bg=CELESTE,
    fg=TEXTO,
    font=("Arial", 10, "bold"),
    relief="flat",
    padx=10,
    pady=6,
    command=anterior
).grid(row=0, column=3, padx=5)

tk.Button(
    frame_controles,
    text="Siguiente ▶",
    bg=LILA,
    fg=TEXTO,
    font=("Arial", 10, "bold"),
    relief="flat",
    padx=10,
    pady=6,
    command=siguiente
).grid(row=0, column=4, padx=5)

tk.Button(
    frame_controles,
    text="↻ Reiniciar",
    bg=VERDE,
    fg=TEXTO,
    font=("Arial", 10, "bold"),
    relief="flat",
    padx=10,
    pady=6,
    command=reiniciar
).grid(row=0, column=5, padx=5)

# ================== CANVAS ==================
canvas = tk.Canvas(
    ventana,
    width=950,
    height=380,
    bg="#FFFBFE",
    highlightthickness=2,
    highlightbackground="#E6D5F6"
)
canvas.pack(pady=10)

etiqueta_movimiento = tk.Label(
    ventana,
    text="Movimiento 0",
    font=("Arial", 12, "bold"),
    bg=FONDO,
    fg=MORADO
)
etiqueta_movimiento.pack(pady=5)

# ================== MOVIMIENTO MANUAL ==================
frame_manual = tk.Frame(ventana, bg=FONDO)
frame_manual.pack(pady=5)

tk.Label(
    frame_manual,
    text="Desplazamiento manual:",
    font=("Arial", 11, "bold"),
    bg=FONDO,
    fg=TEXTO
).grid(row=0, column=0, padx=5)

combo_origen = ttk.Combobox(
    frame_manual,
    values=["A", "B", "C"],
    width=5,
    state="readonly"
)
combo_origen.grid(row=0, column=1, padx=5)
combo_origen.set("A")

tk.Label(
    frame_manual,
    text="hacia",
    font=("Arial", 11),
    bg=FONDO,
    fg=TEXTO
).grid(row=0, column=2, padx=5)

combo_destino = ttk.Combobox(
    frame_manual,
    values=["A", "B", "C"],
    width=5,
    state="readonly"
)
combo_destino.grid(row=0, column=3, padx=5)
combo_destino.set("C")

tk.Button(
    frame_manual,
    text="💜 Mover disco",
    bg=AMARILLO,
    fg=TEXTO,
    font=("Arial", 10, "bold"),
    relief="flat",
    padx=10,
    pady=5,
    command=mover_manual
).grid(row=0, column=4, padx=10)

# ================== TABLA ==================
tk.Label(
    ventana,
    text="📋 PRUEBA DE ESCRITORIO",
    font=("Arial", 15, "bold"),
    bg=FONDO,
    fg=MORADO
).pack(pady=5)

columnas = ("Paso", "Movimiento", "A", "B", "C")

tabla = ttk.Treeview(
    ventana,
    columns=columnas,
    show="headings",
    height=8
)

tabla.heading("Paso", text="Paso")
tabla.heading("Movimiento", text="Movimiento")
tabla.heading("A", text="Torre A")
tabla.heading("B", text="Torre B")
tabla.heading("C", text="Torre C")

tabla.column("Paso", width=60, anchor="center")
tabla.column("Movimiento", width=200, anchor="center")
tabla.column("A", width=160, anchor="center")
tabla.column("B", width=160, anchor="center")
tabla.column("C", width=160, anchor="center")

tabla.pack(padx=10, pady=10)

# ================== ESTILO TABLA ==================
estilo = ttk.Style()
estilo.theme_use("clam")

estilo.configure(
    "Treeview",
    background="#FFF9FD",
    foreground=TEXTO,
    rowheight=27,
    fieldbackground="#FFF9FD",
    font=("Arial", 10)
)

estilo.configure(
    "Treeview.Heading",
    background="#E4D4F8",
    foreground=TEXTO,
    font=("Arial", 10, "bold")
)

# ================== INICIO ==================
iniciar()

ventana.mainloop()
