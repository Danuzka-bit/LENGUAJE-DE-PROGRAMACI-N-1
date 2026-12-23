"""
Torres de Hanoi - tkinter, interfaz renovada (pastel, tarjetas, botones redondeados).
- Tú puedes mover los discos (botones "Sacar de" / "Poner en" o clic en los palos).
- El algoritmo recursivo da pistas y resuelve desde donde estés.
- Con 3 discos y sin errores: A>C, A>B, C>B, A>C, B>A, B>C, A>C (tu prueba de escritorio).
Numeración como en el cuaderno: 1 = disco más grande ... N = el más pequeño.
"""
import json
import math
import os
import random
import time
import tkinter as tk
from tkinter import ttk, simpledialog

RANK_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ranking_hanoi.json")


def cargar_ranking():
    try:
        with open(RANK_FILE, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []


def guardar_ranking(datos):
    try:
        with open(RANK_FILE, "w", encoding="utf-8") as f:
            json.dump(datos, f, ensure_ascii=False, indent=1)
    except Exception:
        pass


# ---------- Algoritmo recursivo ----------
def hanoi(n, origen, destino, auxiliar, movimientos):
    """Versión clásica: mueve n discos de origen a destino."""
    if n == 0:
        return
    hanoi(n - 1, origen, auxiliar, destino, movimientos)
    movimientos.append((n, origen, destino))
    hanoi(n - 1, auxiliar, destino, origen, movimientos)


def calcular_plan(pegs, N, destino="C"):
    """Recursivo: movimientos para llevar TODOS los discos a 'destino'
    desde la situación actual (sirve aunque ya hayas movido discos)."""
    est = {k: list(v) for k, v in pegs.items()}
    movs = []

    def donde(s):
        return next(k for k in est if s in est[k])

    def torre(k, dest):                      # mover discos 1..k (tamaño k = el mayor de ellos)
        if k == 0:
            return
        src = donde(k)
        if src == dest:
            torre(k - 1, dest)
            return
        otro = ({"A", "B", "C"} - {src, dest}).pop()
        torre(k - 1, otro)
        est[src].pop()
        est[dest].append(k)
        movs.append((k, src, dest))
        torre(k - 1, dest)

    torre(N, destino)
    return movs


# ---------- Estilo ----------
BG = "#EEF6FF"
CARD = "#FFFFFF"
BORDE = "#D3E6F5"
TEXTO = "#3B3B5C"
MUTED = "#8A93AD"
AZUL = "#2F80A8"
PALETA = ["#FF8F70", "#FFB86B", "#FFD84D", "#7ED9A0", "#7DBEFF", "#B9A2FF"]
PALO = "#C49A7A"
PALO_SEL = "#FFB84D"
BASE = "#7FCFAE"

FAM = "Segoe UI"
FUENTE = (FAM, 11, "bold")
FUENTE_N = (FAM, 10)
FUENTE_G = (FAM, 22, "bold")
FUENTE_S = (FAM, 9, "bold")
FUENTE_V = (FAM, 16, "bold")

W, H = 720, 440
BASE_Y = 380
ALTO = 30
XS = {"A": 120, "B": 360, "C": 600}


def mezclar(c1, c2, t):
    """Mezcla dos colores hex (t=0 -> c1, t=1 -> c2)."""
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]
    b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def pts_red(x1, y1, x2, y2, r):
    return [x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r, x2, y2 - r, x2, y2,
            x2 - r, y2, x1 + r, y2, x1, y2, x1, y2 - r, x1, y1 + r, x1, y1]


class Boton(tk.Canvas):
    """Botón redondeado con efecto hover / presionado / seleccionado."""

    def __init__(self, parent, texto, comando, color, ancho=110, alto=38,
                 fondo=CARD, fg=TEXTO):
        super().__init__(parent, width=ancho, height=alto, bg=fondo,
                         highlightthickness=0, cursor="hand2")
        self.texto, self.comando, self.color, self.fg = texto, comando, color, fg
        self.ancho, self.alto = ancho, alto
        self.hover = self.down = self.sel = False
        self.bind("<Enter>", lambda e: self._set(hover=True))
        self.bind("<Leave>", lambda e: self._set(hover=False, down=False))
        self.bind("<ButtonPress-1>", lambda e: self._set(down=True))
        self.bind("<ButtonRelease-1>", self._soltar)
        self.dibujar()

    def _set(self, **kw):
        for k, v in kw.items():
            setattr(self, k, v)
        self.dibujar()

    def _soltar(self, _):
        if self.down:
            self.down = False
            self.dibujar()
            if self.comando:
                self.comando()

    def set_text(self, texto):
        self.texto = texto
        self.dibujar()

    def set_sel(self, valor):
        if self.sel != valor:
            self.sel = valor
            self.dibujar()

    def dibujar(self):
        self.delete("all")
        w, h = self.ancho, self.alto
        c = self.color
        if self.sel:
            c = mezclar(c, "#000000", 0.15)
        elif self.hover:
            c = mezclar(c, "#FFFFFF", 0.35)
        dy = 2 if self.down else 0
        self.create_polygon(pts_red(2, 5, w - 2, h - 1, 13), smooth=True,
                            fill=mezclar(self.color, "#000000", 0.22), outline="")
        self.create_polygon(pts_red(2, 2 + dy, w - 2, h - 4 + dy, 13), smooth=True,
                            fill=c, outline="")
        if self.sel:
            self.create_polygon(pts_red(2, 2 + dy, w - 2, h - 4 + dy, 13), smooth=True,
                                fill="", outline="white", width=2)
        self.create_text(w / 2, (h - 2) / 2 + dy, text=self.texto,
                         font=FUENTE, fill=self.fg)


def estilo_tabla():
    st = ttk.Style()
    try:
        st.theme_use("clam")
    except tk.TclError:
        pass
    st.configure("Treeview", font=FUENTE_N, rowheight=26, background="white",
                 fieldbackground="white", foreground=TEXTO, borderwidth=0)
    st.configure("Treeview.Heading", font=FUENTE_S, background="#7DBEFF",
                 foreground="white", relief="flat", borderwidth=0)
    st.map("Treeview.Heading", background=[("active", "#6AAEF0")])


def tarjeta(parent, **kw):
    return tk.Frame(parent, bg=CARD, highlightbackground=BORDE,
                    highlightthickness=2, **kw)


class App:
    def __init__(self, root):
        self.root = root
        root.title("🗼 Torres de Hanoi")
        root.configure(bg=BG)
        root.resizable(False, False)
        estilo_tabla()

        root.update_idletasks()
        nom = simpledialog.askstring("¡Hola! 👋", "¿Cómo te llamas? 😊", parent=root)
        self.nombre = (nom or "").strip()[:15] or "Jugador"

        root.columnconfigure(0, weight=1)

        # --- Cabecera ---
        cab = tk.Frame(root, bg=BG)
        cab.grid(row=0, column=0, columnspan=2, sticky="ew", padx=14, pady=(12, 0))
        tk.Label(cab, text="🗼 Torres de Hanoi", font=FUENTE_G, bg=BG,
                 fg=AZUL).pack(side="left")
        chip = tk.Frame(cab, bg="#C9B6FF", padx=14, pady=4)
        chip.pack(side="right")
        self.titulo = tk.Label(chip, font=FUENTE, bg="#C9B6FF", fg="white")
        self.titulo.pack()

        # Mensaje principal (banner)
        self.banner = tk.Frame(root, bg=CARD, highlightbackground=BORDE,
                               highlightthickness=2)
        self.banner.grid(row=1, column=0, columnspan=2, sticky="ew", padx=14, pady=8)
        self.info = tk.Label(self.banner, text="", font=FUENTE, bg=CARD, fg=TEXTO,
                             pady=7)
        self.info.pack()

        # --- Estadísticas ---
        stats = tk.Frame(root, bg=BG)
        stats.grid(row=2, column=0, columnspan=2, padx=14, sticky="ew")
        for i in range(4):
            stats.columnconfigure(i, weight=1, uniform="s")
        self.v_mov = self._stat(stats, 0, "🎯 MOVIMIENTOS", "#FF8F70")
        self.v_min = self._stat(stats, 1, "⭐ MÍNIMO", "#E0A800")
        self.v_t = self._stat(stats, 2, "⏱ TIEMPO", AZUL)
        pc = tarjeta(stats)
        pc.grid(row=0, column=3, sticky="nsew", padx=4)
        tk.Label(pc, text="🏁 PROGRESO", font=FUENTE_S, bg=CARD, fg=MUTED).pack(pady=(6, 0))
        self.prog = tk.Canvas(pc, width=150, height=16, bg=CARD, highlightthickness=0)
        self.prog.pack(pady=(4, 10))

        # --- Zona de juego ---
        self.canvas = tk.Canvas(root, width=W, height=H, bg="#DFF4FF",
                                highlightthickness=4, highlightbackground="#7DBEFF")
        self.canvas.grid(row=3, column=0, padx=(14, 8), pady=10)
        self.canvas.bind("<Button-1>", self.clic_canvas)

        panel = tarjeta(root, padx=10, pady=8)
        panel.grid(row=3, column=1, padx=(0, 14), pady=10, sticky="ns")
        tk.Label(panel, text="📝 Prueba de escritorio", font=FUENTE, bg=CARD,
                 fg=AZUL).pack(pady=(0, 6))
        marco = tk.Frame(panel, bg=CARD)
        marco.pack(fill="y", expand=True)
        self.tabla = ttk.Treeview(marco, columns=("n", "d", "o", "t"),
                                  show="headings", height=14)
        for c, t, w in (("n", "Paso", 48), ("d", "Disco", 52),
                        ("o", "De", 42), ("t", "A", 42)):
            self.tabla.heading(c, text=t)
            self.tabla.column(c, width=w, anchor="center")
        sb = ttk.Scrollbar(marco, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=sb.set)
        self.tabla.pack(side="left", fill="y")
        sb.pack(side="left", fill="y")
        self.tabla.tag_configure("ultimo", background="#FFF0A8")

        # --- Fila 1: mover tú mismo ---
        f1 = tarjeta(root, padx=12, pady=8)
        f1.grid(row=4, column=0, columnspan=2, pady=(0, 8))
        tk.Label(f1, text="🎮 Sacar de", font=FUENTE, bg=CARD, fg=TEXTO).pack(side="left", padx=(0, 6))
        self.b_origen = {}
        for k in "ABC":
            b = Boton(f1, f"Palo {k}", lambda k=k: self.elegir_origen(k),
                      "#FFD59E", ancho=86)
            b.pack(side="left", padx=3)
            self.b_origen[k] = b
        tk.Label(f1, text="   ➜  Poner en", font=FUENTE, bg=CARD, fg=TEXTO).pack(side="left", padx=6)
        self.b_destino = {}
        for k in "ABC":
            b = Boton(f1, f"Palo {k}", lambda k=k: self.elegir_destino(k),
                      "#9BE3B0", ancho=86)
            b.pack(side="left", padx=3)
            self.b_destino[k] = b

        # --- Fila 2: ayuda y control ---
        f2 = tk.Frame(root, bg=BG)
        f2.grid(row=5, column=0, columnspan=2, pady=(0, 14))
        ay = tarjeta(f2, padx=10, pady=8)
        ay.pack(side="left", padx=6)
        self.btn_auto = None
        for texto, cmd, color, ancho in (
            ("⏮ Reiniciar", self.reiniciar, "#FFC8A2", 104),
            ("↩ Deshacer", self.deshacer, "#FFD59E", 104),
            ("💡 Pista", self.pista, "#FFF09E", 84),
            ("Siguiente ▶", self.siguiente, "#9BE3B0", 110),
            ("▶▶ Resolver solo", self.auto, "#8EC9FF", 140),
        ):
            b = Boton(ay, texto, cmd, color, ancho=ancho)
            b.pack(side="left", padx=3)
            if "Resolver" in texto:
                self.btn_auto = b

        ex = tarjeta(f2, padx=10, pady=8)
        ex.pack(side="left", padx=6)
        Boton(ex, "🏆 Ranking", self.ver_ranking, "#C9B6FF", ancho=104).pack(side="left", padx=3)
        Boton(ex, "👤 Jugador", self.cambiar_jugador, "#B5EAD7", ancho=104).pack(side="left", padx=3)
        tk.Label(ex, text="Discos", font=FUENTE, bg=CARD, fg=TEXTO).pack(side="left", padx=(10, 4))
        self.nvar = tk.StringVar(value="3")
        tk.Spinbox(ex, from_=1, to=6, width=3, font=FUENTE, textvariable=self.nvar,
                   command=self.reiniciar, state="readonly", relief="flat",
                   readonlybackground="#F1F7FD", justify="center").pack(side="left")

        self.ocupado = False
        self.jugando = False
        self.celebrando = False
        self.cel_job = None
        self.cel_t = 0
        self.crear_fondo()
        self.reiniciar()
        self.reloj()
        self.animar_fondo()

    def _stat(self, parent, col, titulo, color):
        c = tarjeta(parent)
        c.grid(row=0, column=col, sticky="nsew", padx=4)
        tk.Label(c, text=titulo, font=FUENTE_S, bg=CARD, fg=MUTED).pack(pady=(6, 0))
        v = tk.Label(c, text="0", font=FUENTE_V, bg=CARD, fg=color)
        v.pack(pady=(0, 6))
        return v

    # ---------- estado ----------
    def reiniciar(self):
        if self.ocupado:
            self.root.after(150, self.reiniciar)
            return
        self.jugando = False
        self.btn_auto.set_text("▶▶ Resolver solo")
        self.detener_celebracion()
        self.N = int(self.nvar.get())
        self.minimo = 2 ** self.N - 1
        self.pegs = {"A": list(range(self.N, 0, -1)), "B": [], "C": []}
        self.hist = []
        self.sel = None
        self.t0 = None
        self.t_fin = None
        self.ayuda = False
        self.titulo.config(text=f"👤 {self.nombre}")
        self.tabla.delete(*self.tabla.get_children())
        self.mensaje(f"¡Hola {self.nombre}! Lleva los {self.N} discos del palo A al palo C 🎯")
        self.actualizar_contador()
        self.refrescar_botones()
        self.dibujar()

    def etiqueta(self, tam):
        return self.N - tam + 1          # 1 = más grande, como en el cuaderno

    def mensaje(self, texto, color=TEXTO):
        self.info.config(text=texto, fg=color)

    def tiempo(self):
        if self.t0 is None:
            return 0
        return int((self.t_fin or time.time()) - self.t0)

    def actualizar_contador(self):
        t = self.tiempo()
        self.v_mov.config(text=str(len(self.hist)))
        self.v_min.config(text=str(self.minimo))
        self.v_t.config(text=f"{t // 60:02d}:{t % 60:02d}")
        self.dibujar_progreso()

    def dibujar_progreso(self):
        p = self.prog
        p.delete("all")
        p.create_polygon(pts_red(0, 0, 150, 16, 8), smooth=True, fill="#E4EEF7", outline="")
        frac = len(self.pegs["C"]) / self.N if getattr(self, "N", 0) else 0
        if frac > 0:
            p.create_polygon(pts_red(0, 0, max(16, 150 * frac), 16, 8), smooth=True,
                             fill="#7ED9A0", outline="")

    def reloj(self):
        self.actualizar_contador()
        self.root.after(500, self.reloj)

    def cambiar_jugador(self):
        if self.ocupado:
            return
        nom = simpledialog.askstring("Nuevo jugador 👤", "¿Cómo te llamas? 😊",
                                     parent=self.root, initialvalue=self.nombre)
        if nom and nom.strip():
            self.nombre = nom.strip()[:15]
        self.reiniciar()

    def ver_ranking(self):
        v = tk.Toplevel(self.root)
        v.title("🏆 Ranking")
        v.configure(bg=BG)
        v.resizable(False, False)
        tk.Label(v, text=f"🏆 Mejores con {self.N} discos", font=FUENTE_G,
                 bg=BG, fg=AZUL).pack(padx=20, pady=(14, 8))
        marco = tarjeta(v, padx=10, pady=10)
        marco.pack(padx=20, pady=(0, 16))
        t = ttk.Treeview(marco, columns=("p", "n", "m", "t", "e"), show="headings", height=10)
        for c, h, w in (("p", "#", 40), ("n", "Jugador", 140), ("m", "Movs", 65),
                        ("t", "Tiempo", 75), ("e", "Estrellas", 90)):
            t.heading(c, text=h)
            t.column(c, width=w, anchor="center")
        datos = sorted((r for r in cargar_ranking() if r["discos"] == self.N),
                       key=lambda r: (r["movs"], r["tiempo"]))[:10]
        medallas = {1: "🥇", 2: "🥈", 3: "🥉"}
        for i, r in enumerate(datos, 1):
            t.insert("", "end", values=(medallas.get(i, i), r["nombre"], r["movs"],
                     f"{r['tiempo'] // 60:02d}:{r['tiempo'] % 60:02d}", "⭐" * r["estrellas"]))
        t.pack()

    def refrescar_botones(self):
        for k, b in self.b_origen.items():
            b.set_sel(self.sel == k)

    def ganaste(self):
        return len(self.pegs["C"]) == self.N

    # ---------- fondo animado ----------
    def crear_fondo(self):
        c = self.canvas
        top, bot = (150, 214, 255), (225, 252, 238)
        franjas = 40
        for i in range(franjas):
            col = "#%02x%02x%02x" % tuple(int(top[k] + (bot[k] - top[k]) * i / (franjas - 1))
                                           for k in range(3))
            c.create_rectangle(0, i * H / franjas, W, (i + 1) * H / franjas + 1,
                               fill=col, outline="", tags=("bg",))
        self.halo = c.create_oval(W - 100, 10, W - 20, 90, fill="#FFF3B8", outline="", tags=("bg",))
        c.create_oval(W - 88, 22, W - 32, 78, fill="#FFE066", outline="", tags=("bg",))
        self.nubes = []
        for i, (x, y, esc) in enumerate(((60, 50, 1.0), (330, 95, 0.8), (560, 40, 1.2))):
            tag = f"nube{i}"
            for dx, dy, r in ((0, 0, 22), (24, -10, 28), (52, 0, 22), (26, 8, 24)):
                c.create_oval(x + dx * esc - r * esc, y + dy * esc - r * esc * 0.7,
                              x + dx * esc + r * esc, y + dy * esc + r * esc * 0.7,
                              fill="white", outline="", tags=("bg", tag))
            self.nubes.append((tag, 0.25 + 0.15 * i))
        self.nubes_x = [0.0] * len(self.nubes)
        self.burbujas = []
        for _ in range(14):
            r = random.randint(6, 16)
            x, y = random.randint(20, W - 20), random.randint(0, H)
            idb = c.create_oval(x - r, y - r, x + r, y + r, fill="#EAF8FF", outline="white",
                                width=2, tags=("bg",))
            self.burbujas.append({"id": idb, "x": x, "y": y, "r": r,
                                  "v": random.uniform(0.3, 0.9),
                                  "f": random.uniform(0, 6.28)})
        self.tick = 0

    def animar_fondo(self):
        c = self.canvas
        self.tick += 1
        for i, (tag, vel) in enumerate(self.nubes):
            c.move(tag, vel, 0)
            self.nubes_x[i] += vel
            if self.nubes_x[i] > W + 120:
                c.move(tag, -(W + 300), 0)
                self.nubes_x[i] -= W + 300
        for b in self.burbujas:
            b["y"] -= b["v"]
            b["f"] += 0.04
            if b["y"] < -b["r"]:
                b["y"] = H + b["r"]
                b["x"] = random.randint(20, W - 20)
            x = b["x"] + 10 * math.sin(b["f"])
            c.coords(b["id"], x - b["r"], b["y"] - b["r"], x + b["r"], b["y"] + b["r"])
        g = 6 * (1 + math.sin(self.tick / 25))
        c.coords(self.halo, W - 100 - g, 10 - g, W - 20 + g, 90 + g)
        self.root.after(40, self.animar_fondo)

    # ---------- dibujo ----------
    def rect_red(self, x1, y1, x2, y2, r, **kw):
        return self.canvas.create_polygon(pts_red(x1, y1, x2, y2, r), smooth=True, **kw)

    def disco(self, tam, cx, y):
        ancho = min(50 + tam * (150 // self.N), 190) if self.N > 1 else 120
        color = PALETA[(self.etiqueta(tam) - 1) % len(PALETA)]
        x1, x2 = cx - ancho / 2, cx + ancho / 2
        # sombra, cuerpo, borde y brillo
        self.rect_red(x1 + 3, y - ALTO + 5, x2 + 3, y + 4, 13, fill="#A9BFD1", outline="")
        self.rect_red(x1, y - ALTO, x2, y, 13, fill=color,
                      outline=mezclar(color, "#000000", 0.18), width=2)
        self.rect_red(x1 + 10, y - ALTO + 4, x2 - 10, y - ALTO + 10, 3,
                      fill=mezclar(color, "#FFFFFF", 0.55), outline="")
        # número dentro de una burbuja blanca
        self.canvas.create_oval(cx - 11, y - ALTO / 2 - 11, cx + 11, y - ALTO / 2 + 11,
                                fill="white", outline="")
        self.canvas.create_text(cx, y - ALTO / 2, text=str(self.etiqueta(tam)),
                                font=FUENTE, fill=TEXTO)

    def dibujar(self, mov=None):
        c = self.canvas
        c.delete("fg")
        antes = set(c.find_all())
        # base con sombra
        self.rect_red(24, BASE_Y + 6, W - 16, BASE_Y + 46, 16, fill="#9CB8C9", outline="")
        self.rect_red(20, BASE_Y, W - 20, BASE_Y + 40, 16, fill=BASE, outline="white", width=3)
        self.rect_red(34, BASE_Y + 6, W - 34, BASE_Y + 12, 3,
                      fill=mezclar(BASE, "#FFFFFF", 0.5), outline="")
        for k, x in XS.items():
            col = PALO_SEL if self.sel == k else PALO
            if self.sel == k:                         # resplandor del palo elegido
                c.create_oval(x - 46, 70, x + 46, BASE_Y + 4, fill="#FFF3C4", outline="")
            self.rect_red(x - 7, 90, x + 7, BASE_Y, 5, fill=col, outline="")
            self.rect_red(x - 3, 96, x - 1, BASE_Y - 6, 1,
                          fill=mezclar(col, "#FFFFFF", 0.45), outline="")
            c.create_oval(x - 9, 82, x + 9, 100, fill=col, outline="")
            c.create_oval(x - 20, BASE_Y + 8, x + 20, BASE_Y + 36, fill="white",
                          outline=AZUL, width=2)
            c.create_text(x, BASE_Y + 22, text=k, font=FUENTE, fill=AZUL)
            for i, tam in enumerate(self.pegs[k]):
                y = BASE_Y - i * ALTO
                if self.celebrando and k == "C":
                    y -= abs(math.sin(self.cel_t / 5 + i * 0.8)) * (8 + 3 * i)
                if self.sel == k and i == len(self.pegs[k]) - 1 and not mov:
                    y -= 45                      # el disco elegido se levanta
                self.disco(tam, x, y)
        if mov:
            self.disco(*mov)
        for i in c.find_all():
            if i not in antes:
                c.addtag_withtag("fg", i)

    # ---------- celebración ----------
    def celebrar(self, estrellas, movs):
        self.detener_celebracion()
        self.celebrando = True
        self.cel_t = 0
        self.cel_est = estrellas
        self.cel_movs = movs
        self.chispas = []
        self.confeti_p = [self._nuevo_confeti(True) for _ in range(70)]
        self.root.bell()
        self.paso_celebracion()

    def detener_celebracion(self):
        self.celebrando = False
        if self.cel_job is not None:
            self.root.after_cancel(self.cel_job)
            self.cel_job = None
        self.canvas.delete("fx")

    def _nuevo_confeti(self, inicial=False):
        return {"x": random.uniform(0, W),
                "y": random.uniform(-300, -5) if inicial else random.uniform(-40, -5),
                "vx": random.uniform(-0.8, 0.8), "vy": random.uniform(2.0, 4.2),
                "r": random.randint(4, 8), "f": random.uniform(0, 6.28),
                "col": random.choice(PALETA + ["#FF6F91", "#FFFFFF"]),
                "forma": random.choice("rrroe"), "emo": random.choice("⭐🎈💖✨🎉")}

    def paso_celebracion(self):
        if not self.celebrando:
            return
        c = self.canvas
        self.cel_t += 1
        t = self.cel_t
        c.delete("fx")
        self.dibujar()                       # los discos del palo C bailan

        # confeti que cae sin parar
        for p in self.confeti_p:
            p["y"] += p["vy"]
            p["f"] += 0.15
            p["x"] += p["vx"] + math.sin(p["f"]) * 1.2
            if p["y"] > H + 10:
                p.update(self._nuevo_confeti())
            x, y, r = p["x"], p["y"], p["r"]
            if p["forma"] == "r":
                w = r * abs(math.cos(p["f"])) + 1
                c.create_rectangle(x - w, y - r, x + w, y + r, fill=p["col"],
                                   outline="", tags=("fx",))
            elif p["forma"] == "o":
                c.create_oval(x - r / 2, y - r / 2, x + r / 2, y + r / 2, fill=p["col"],
                              outline="", tags=("fx",))
            else:
                c.create_text(x, y, text=p["emo"], font=("Arial", 14), tags=("fx",))

        # fuegos artificiales
        if t >= 8 and t % 26 == 8:
            fx, fy = random.randint(100, W - 100), random.randint(70, 230)
            col = random.choice(PALETA + ["#FF6F91"])
            for j in range(24):
                a = j / 24 * 2 * math.pi + random.uniform(-0.1, 0.1)
                v = random.uniform(2.0, 4.2)
                self.chispas.append({"x": fx, "y": fy, "vx": math.cos(a) * v,
                                     "vy": math.sin(a) * v, "vida": 34, "col": col})
        vivas = []
        for sp in self.chispas:
            sp["x"] += sp["vx"]
            sp["y"] += sp["vy"]
            sp["vy"] += 0.1
            sp["vx"] *= 0.98
            sp["vida"] -= 1
            if sp["vida"] > 0:
                k = sp["vida"] / 34
                r = 1 + 3 * k
                c.create_oval(sp["x"] - r, sp["y"] - r, sp["x"] + r, sp["y"] + r,
                              fill=mezclar("#DFF4FF", sp["col"], k), outline="", tags=("fx",))
                vivas.append(sp)
        self.chispas = vivas

        # cartel que "rebota" al aparecer y luego late suavemente
        pr = min(1.0, t / 20)
        sc = 1 + 2.70158 * (pr - 1) ** 3 + 1.70158 * (pr - 1) ** 2
        if pr >= 1:
            sc = 1 + 0.04 * math.sin(t / 6)
        if sc > 0.05:
            cx, cy = W / 2, 135
            bw, bh = 400 * sc, 112 * sc
            self.rect_red(cx - bw / 2 + 4, cy - bh / 2 + 6, cx + bw / 2 + 4, cy + bh / 2 + 6,
                          26 * sc, fill="#9CB8C9", outline="", tags=("fx",))
            self.rect_red(cx - bw / 2, cy - bh / 2, cx + bw / 2, cy + bh / 2, 26 * sc,
                          fill="white", outline="#FFD84D", width=4, tags=("fx",))
            c.create_text(cx, cy - 20 * sc, text="🏆 ¡GANASTE! 🏆",
                          font=(FAM, max(1, int(28 * sc)), "bold"), fill="#FF8F70", tags=("fx",))
            mostrar = min(self.cel_est, (t - 20) // 10 + 1) if t >= 20 else 0
            c.create_text(cx, cy + 12 * sc, text="⭐" * mostrar,
                          font=(FAM, max(1, int(20 * sc))), tags=("fx",))
            c.create_text(cx, cy + 38 * sc,
                          text=f"{self.cel_movs} movimientos · ¡Bravo {self.nombre}!",
                          font=(FAM, max(1, int(11 * sc)), "bold"), fill=TEXTO, tags=("fx",))

        self.cel_job = self.root.after(33, self.paso_celebracion)

    # ---------- animación ----------
    def mover(self, n, o, d, fin):
        self.pegs[o].pop()
        x0, y0 = XS[o], BASE_Y - len(self.pegs[o]) * ALTO
        x1, y1 = XS[d], BASE_Y - len(self.pegs[d]) * ALTO
        alto = 70
        frames = []
        for (ax, ay, bx, by) in ((x0, y0, x0, alto), (x0, alto, x1, alto), (x1, alto, x1, y1)):
            for i in range(1, 15):
                frames.append((ax + (bx - ax) * i / 14, ay + (by - ay) * i / 14))
        self.ocupado = True

        def paso(i=0):
            if i < len(frames):
                self.dibujar((n, *frames[i]))
                self.root.after(12, paso, i + 1)
            else:
                self.pegs[d].append(n)
                self.ocupado = False
                self.dibujar()
                self.actualizar_contador()
                fin()
        paso()

    # ---------- movimientos del jugador ----------
    def elegir_origen(self, k):
        if self.ocupado:
            return
        if self.celebrando:
            self.mensaje("🎉 ¡Ya ganaste! Pulsa Reiniciar para jugar otra vez", "#2E9E5B")
            return
        if not self.pegs[k]:
            self.mensaje(f"El palo {k} está vacío 🙈 Elige otro.", "#D9534F")
            return
        self.sel = k
        self.mensaje(f"Disco {self.etiqueta(self.pegs[k][-1])} listo ✋ ¿A qué palo lo pongo?")
        self.refrescar_botones()
        self.dibujar()

    def elegir_destino(self, d):
        if self.ocupado:
            return
        if self.sel is None:
            self.mensaje("Primero elige de qué palo sacar el disco 👆", "#D9534F")
            return
        o, self.sel = self.sel, None
        self.refrescar_botones()
        if o == d:
            self.mensaje("Lo dejaste en el mismo palo 😄")
            self.dibujar()
            return
        n = self.pegs[o][-1]
        if self.pegs[d] and self.pegs[d][-1] < n:
            self.mensaje("¡Ups! Un disco grande no puede ir sobre uno pequeño 🙈", "#D9534F")
            self.root.bell()
            self.dibujar()
            return
        self.ejecutar(n, o, d)

    def clic_canvas(self, ev):
        k = min(XS, key=lambda p: abs(XS[p] - ev.x))
        if self.sel is None:
            self.elegir_origen(k)
        else:
            self.elegir_destino(k)

    def ejecutar(self, n, o, d, fin=None):
        if self.t0 is None:
            self.t0 = time.time()
        self.hist.append((n, o, d))
        i = len(self.hist)
        for it in self.tabla.get_children():
            self.tabla.item(it, tags=())
        self.tabla.insert("", "end", iid=str(i), tags=("ultimo",),
                          values=(i, self.etiqueta(n), o, d))
        self.tabla.see(str(i))
        self.actualizar_contador()
        self.mensaje(f"Moviste el disco {self.etiqueta(n)} de {o} → {d}")

        def listo():
            if self.ganaste():
                self.jugando = False
                self.btn_auto.set_text("▶▶ Resolver solo")
                self.t_fin = time.time()
                m = len(self.hist)
                est = 3 if m == self.minimo else 2 if m <= self.minimo * 1.5 else 1
                if self.ayuda:
                    extra = "(con ayuda automática, no entra al ranking)"
                else:
                    extra = "¡PERFECTO! 🏆" if est == 3 else f"(se puede en {self.minimo} 😉)"
                    r = cargar_ranking()
                    r.append({"nombre": self.nombre, "discos": self.N, "movs": m,
                              "tiempo": self.tiempo(), "estrellas": est})
                    guardar_ranking(r)
                self.mensaje(f"🎉 ¡Bravo {self.nombre}! {m} movimientos "
                             f"{'⭐' * est} {extra}", "#2E9E5B")
                self.celebrar(est, m)
            elif fin:
                fin()
        self.mover(n, o, d, listo)

    # ---------- ayudas ----------
    def deshacer(self):
        if self.ocupado or not self.hist:
            return
        self.jugando = False
        self.btn_auto.set_text("▶▶ Resolver solo")
        self.sel = None
        self.refrescar_botones()
        self.t_fin = None
        self.detener_celebracion()
        n, o, d = self.hist.pop()
        self.tabla.delete(str(len(self.hist) + 1))
        if self.hist:
            self.tabla.item(str(len(self.hist)), tags=("ultimo",))
        self.actualizar_contador()
        self.mensaje(f"Deshiciste: el disco {self.etiqueta(n)} vuelve a {o}")
        self.mover(n, d, o, lambda: None)

    def pista(self):
        if self.ocupado or self.ganaste():
            return
        n, o, d = calcular_plan(self.pegs, self.N)[0]
        self.sel = o
        self.refrescar_botones()
        self.dibujar()
        self.mensaje(f"💡 Pista: mueve el disco {self.etiqueta(n)} del palo {o} al palo {d}")

    def siguiente(self):
        if self.ocupado or self.ganaste():
            return
        self.sel = None
        self.refrescar_botones()
        self.ayuda = True
        n, o, d = calcular_plan(self.pegs, self.N)[0]
        self.ejecutar(n, o, d)

    def auto(self):
        if self.jugando:
            self.jugando = False
            self.btn_auto.set_text("▶▶ Resolver solo")
            return
        if self.ganaste():
            return
        self.jugando = True
        self.ayuda = True
        self.btn_auto.set_text("⏸ Pausa")
        self.sel = None
        self.refrescar_botones()
        self.paso_auto()

    def paso_auto(self):
        if not self.jugando or self.ganaste():
            return
        n, o, d = calcular_plan(self.pegs, self.N)[0]
        self.ejecutar(n, o, d, lambda: self.root.after(300, self.paso_auto))


if __name__ == "__main__":
    root = tk.Tk()
    App(root)
    root.mainloop()
