import tkinter as tk
from tkinter import ttk


def burbuja_con_bandera(platos, precios, unidades, ingresos):
    n = len(ingresos)
    p = list(platos)
    pr = list(precios)
    u = list(unidades)
    ing = list(ingresos)

    comparaciones = 0
    intercambios = 0
    pasadas = 0
    bandera = True

    i = 0
    while i < n - 1 and bandera:
        bandera = False
        pasadas += 1
        for j in range(n - 1 - i):
            comparaciones += 1
            debe_cambiar = False
            if ing[j] < ing[j + 1]:
                debe_cambiar = True
            elif ing[j] == ing[j + 1] and u[j] < u[j + 1]:
                debe_cambiar = True

            if debe_cambiar:
                p[j], p[j + 1] = p[j + 1], p[j]
                pr[j], pr[j + 1] = pr[j + 1], pr[j]
                u[j], u[j + 1] = u[j + 1], u[j]
                ing[j], ing[j + 1] = ing[j + 1], ing[j]
                intercambios += 1
                bandera = True
        i += 1

    return p, pr, u, ing, pasadas, comparaciones, intercambios


def busqueda_secuencial_nombre(platos, objetivo):
    objetivo_limpio = objetivo.strip().lower()
    for idx, nombre in enumerate(platos):
        if nombre.strip().lower() == objetivo_limpio:
            return idx + 1
    return -1


def busqueda_secuencial_menor_250(platos, ingresos):
    for idx, monto in enumerate(ingresos):
        if monto < 250:
            return idx, platos[idx], monto
    return -1, None, None


class BotonMovil(tk.Canvas):
    """Boton grafico en Canvas que se desplaza y cambia de color al pasar el mouse."""

    def __init__(
        self,
        parent,
        texto,
        comando,
        ancho=185,
        alto=42,
        bg_padre="#efe6f7",
        color_normal="#644b74",
        color_hover="#d96b9e",
        color_texto="#ffffff",
        icono="✦",
    ):
        super().__init__(
            parent,
            width=ancho + 10,
            height=alto + 10,
            bg=bg_padre,
            highlightthickness=0,
            bd=0,
            cursor="hand2",
        )
        self.texto = texto
        self.comando = comando
        self.ancho = ancho
        self.alto = alto
        self.color_normal = color_normal
        self.color_hover = color_hover
        self.color_texto = color_texto
        self.icono = icono

        self.offset_x = 4
        self.offset_y = 4
        self.target_x = 4
        self.target_y = 2
        self.hover = False
        self._job = None

        self._dibujar()
        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        self.bind("<Button-1>", self._on_press)
        self.bind("<ButtonRelease-1>", self._on_release)

    def _dibujar(self):
        self.delete("all")
        x0, y0 = self.offset_x, self.offset_y
        x1, y1 = x0 + self.ancho, y0 + self.alto

        # Sombra suave desplazada
        self.create_rectangle(x0 + 3, y0 + 4, x1 + 3, y1 + 4, fill="#d7c2eb", outline="")

        # Cuerpo principal
        fill_col = self.color_hover if self.hover else self.color_normal
        self.create_rectangle(x0, y0, x1, y1, fill=fill_col, outline="#4d437b", width=1)

        # Detalle decorativo lateral rosa/lila
        acento = "#fce7f3" if not self.hover else "#ffffff"
        self.create_rectangle(x0, y0, x0 + 7, y1, fill=acento, outline="")

        self.create_text(
            (x0 + x1) / 2 + 3,
            (y0 + y1) / 2,
            text=f"{self.icono}  {self.texto}",
            fill=self.color_texto,
            font=("Segoe UI", 9, "bold"),
        )

    def _animar_paso(self):
        dx = self.target_x - self.offset_x
        dy = self.target_y - self.offset_y
        if abs(dx) < 0.4 and abs(dy) < 0.4:
            self.offset_x = self.target_x
            self.offset_y = self.target_y
            self._dibujar()
            self._job = None
            return
        self.offset_x += dx * 0.45
        self.offset_y += dy * 0.45
        self._dibujar()
        self._job = self.after(16, self._animar_paso)

    def _iniciar_animacion(self, tx, ty):
        self.target_x = tx
        self.target_y = ty
        if self._job is None:
            self._job = self.after(16, self._animar_paso)

    def _on_enter(self, _event):
        self.hover = True
        self._iniciar_animacion(7, 1)

    def _on_leave(self, _event):
        self.hover = False
        self._iniciar_animacion(4, 4)

    def _on_press(self, _event):
        self.offset_x = 6
        self.offset_y = 6
        self._dibujar()

    def _on_release(self, event):
        self._dibujar()
        if 0 <= event.x <= self.ancho + 10 and 0 <= event.y <= self.alto + 10:
            if callable(self.comando):
                self.comando()


class ComedorAnimadoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("El Menú del Comedor Universitario — Botones y Gráficos en Movimiento")
        self.root.geometry("1120x750")
        self.root.minsize(960, 660)

        # Paleta pastel lila, morado y rosa
        self.bg_main = "#f8f3fc"
        self.bg_card = "#ffffff"
        self.bg_soft = "#efe6f7"
        self.pink_soft = "#fce7f3"
        self.purple_dark = "#4d437b"
        self.purple_mid = "#644b74"
        self.pink_accent = "#d96b9e"
        self.text_dark = "#2f243a"
        self.text_muted = "#6e5d7e"
        self.border_color = "#decbf0"

        self.root.configure(bg=self.bg_main)

        # Datos del enunciado: 8 platos en orden de pizarra
        self.platos_base = [
            "Aji de gallina",
            "Chairo",
            "Trucha frita",
            "Lomo saltado",
            "Sopa de quinua",
            "Pollo broaster",
            "Cuy chactado",
            "Tallarin saltado",
        ]
        self.precios_base = [8, 5, 12, 10, 4, 9, 25, 7]
        self.unidades_base = [45, 60, 25, 50, 70, 40, 8, 30]
        self.ingresos_base = [p * u for p, u in zip(self.precios_base, self.unidades_base)]

        self.escenario_actual = "Original (Enunciado)"
        self.animando_burbuja = False
        self.anim_timer = None
        self.flotante_fase = 0.0

        self._configurar_estilos()
        self._construir_interfaz()
        self.cargar_escenario("Original (Enunciado)")
        self._animar_boton_flotante()

    def _configurar_estilos(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure("TNotebook", background=self.bg_main, borderwidth=0)
        style.configure(
            "TNotebook.Tab",
            background=self.bg_soft,
            foreground=self.purple_dark,
            padding=[16, 8],
            font=("Segoe UI", 10, "bold"),
            borderwidth=0,
        )
        style.map(
            "TNotebook.Tab",
            background=[("selected", self.purple_dark)],
            foreground=[("selected", "#ffffff")],
        )

        style.configure(
            "Treeview",
            background="#ffffff",
            foreground=self.text_dark,
            rowheight=27,
            fieldbackground="#ffffff",
            font=("Segoe UI", 10),
            borderwidth=0,
        )
        style.configure(
            "Treeview.Heading",
            background=self.bg_soft,
            foreground=self.purple_dark,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
        )
        style.map(
            "Treeview",
            background=[("selected", self.pink_soft)],
            foreground=[("selected", self.purple_dark)],
        )

    def _construir_interfaz(self):
        # Encabezado superior
        header = tk.Frame(self.root, bg=self.purple_dark, padx=22, pady=12)
        header.pack(fill="x")

        tk.Label(
            header,
            text="El Menú del Comedor Universitario",
            bg=self.purple_dark,
            fg="#ffffff",
            font=("Segoe UI", 17, "bold"),
        ).pack(anchor="w")

        tk.Label(
            header,
            text="Burbuja con Bandera · Búsqueda Secuencial · Botones Gráficos Animados",
            bg=self.purple_dark,
            fg="#f3d9fa",
            font=("Segoe UI", 10),
        ).pack(anchor="w", pady=(2, 0))

        # Barra de botones gráficos móviles para escenarios y acciones
        barra_btns = tk.Frame(self.root, bg=self.bg_soft, padx=16, pady=8)
        barra_btns.pack(fill="x")

        self.btn_orig = BotonMovil(
            barra_btns,
            texto="Escenario Original",
            comando=lambda: self.cargar_escenario("Original (Enunciado)"),
            ancho=165,
            alto=38,
            bg_padre=self.bg_soft,
            color_normal=self.purple_dark,
            color_hover=self.pink_accent,
            icono="♥",
        )
        self.btn_orig.pack(side="left", padx=4)

        self.btn_mejor = BotonMovil(
            barra_btns,
            texto="Mejor Caso (Ord.)",
            comando=lambda: self.cargar_escenario("Mejor caso (Ya ordenado)"),
            ancho=165,
            alto=38,
            bg_padre=self.bg_soft,
            color_normal=self.purple_mid,
            color_hover=self.pink_accent,
            icono="✿",
        )
        self.btn_mejor.pack(side="left", padx=4)

        self.btn_peor = BotonMovil(
            barra_btns,
            texto="Peor Caso (Invert.)",
            comando=lambda: self.cargar_escenario("Peor caso (Invertido)"),
            ancho=165,
            alto=38,
            bg_padre=self.bg_soft,
            color_normal=self.purple_mid,
            color_hover=self.pink_accent,
            icono="✦",
        )
        self.btn_peor.pack(side="left", padx=4)

        self.btn_animar = BotonMovil(
            barra_btns,
            texto="Animar Burbuja",
            comando=self.iniciar_animacion_burbuja,
            ancho=155,
            alto=38,
            bg_padre=self.bg_soft,
            color_normal="#b85b8a",
            color_hover=self.purple_dark,
            icono="▶",
        )
        self.btn_animar.pack(side="left", padx=8)

        # Botón flotante que oscila suavemente a la derecha
        self.canvas_flotante = tk.Canvas(
            barra_btns,
            width=195,
            height=52,
            bg=self.bg_soft,
            highlightthickness=0,
            bd=0,
            cursor="hand2",
        )
        self.canvas_flotante.pack(side="right", padx=6)
        self.canvas_flotante.bind("<Button-1>", lambda _e: self.ir_a_interpretacion())

        # Pestañas
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=16, pady=10)

        self.tab_ranking = tk.Frame(self.notebook, bg=self.bg_main)
        self.tab_busqueda = tk.Frame(self.notebook, bg=self.bg_main)
        self.tab_interpretacion = tk.Frame(self.notebook, bg=self.bg_main)

        self.notebook.add(self.tab_ranking, text="  Ranking & Gráfico  ")
        self.notebook.add(self.tab_busqueda, text="  Búsqueda & Métricas  ")
        self.notebook.add(self.tab_interpretacion, text="  Interpretación  ")

        self._armar_pestana_ranking()
        self._armar_pestana_busqueda()
        self._armar_pestana_interpretacion()

    def _animar_boton_flotante(self):
        import math

        self.flotante_fase += 0.12
        desp_y = int(math.sin(self.flotante_fase) * 4)

        self.canvas_flotante.delete("all")
        x0, y0 = 8, 8 + desp_y
        x1, y1 = 186, 42 + desp_y

        self.canvas_flotante.create_rectangle(x0 + 2, y0 + 3, x1 + 2, y1 + 3, fill="#d7c2eb", outline="")
        self.canvas_flotante.create_rectangle(x0, y0, x1, y1, fill=self.pink_soft, outline=self.pink_accent, width=2)
        self.canvas_flotante.create_text(
            (x0 + x1) / 2,
            (y0 + y1) / 2,
            text="✿ Ver Interpretación",
            fill=self.purple_dark,
            font=("Segoe UI", 9, "bold"),
        )
        self.root.after(45, self._animar_boton_flotante)

    def ir_a_interpretacion(self):
        self.notebook.select(self.tab_interpretacion)

    def _crear_tarjeta_kpi(self, parent, titulo, color_borde):
        card = tk.Frame(
            parent,
            bg=self.bg_card,
            highlightbackground=color_borde,
            highlightthickness=2,
            padx=12,
            pady=7,
        )
        tk.Label(
            card,
            text=titulo,
            bg=self.bg_card,
            fg=self.text_muted,
            font=("Segoe UI", 8, "bold"),
        ).pack(anchor="w")
        lbl_val = tk.Label(
            card,
            text="—",
            bg=self.bg_card,
            fg=self.purple_dark,
            font=("Segoe UI", 12, "bold"),
        )
        lbl_val.pack(anchor="w", pady=(2, 0))
        return card, lbl_val

    def _armar_pestana_ranking(self):
        kpi_frame = tk.Frame(self.tab_ranking, bg=self.bg_main)
        kpi_frame.pack(fill="x", pady=(4, 8))

        self.kpi_total_card, self.lbl_total = self._crear_tarjeta_kpi(kpi_frame, "INGRESO TOTAL", self.purple_mid)
        self.kpi_prom_card, self.lbl_prom = self._crear_tarjeta_kpi(kpi_frame, "PROMEDIO POR PLATO", self.purple_dark)
        self.kpi_sup_card, self.lbl_sup = self._crear_tarjeta_kpi(kpi_frame, "SUPERAN PROMEDIO", self.pink_accent)
        self.kpi_unid_card, self.lbl_unid = self._crear_tarjeta_kpi(kpi_frame, "UNIDADES TOTALES", self.purple_mid)
        self.kpi_masv_card, self.lbl_masv = self._crear_tarjeta_kpi(kpi_frame, "MÁS VENDIDO", self.pink_accent)

        for c in (self.kpi_total_card, self.kpi_prom_card, self.kpi_sup_card, self.kpi_unid_card, self.kpi_masv_card):
            c.pack(side="left", fill="both", expand=True, padx=4)

        cuerpo = tk.Frame(self.tab_ranking, bg=self.bg_main)
        cuerpo.pack(fill="both", expand=True)

        panel_izq = tk.Frame(
            cuerpo,
            bg=self.bg_card,
            highlightbackground=self.border_color,
            highlightthickness=1,
            padx=10,
            pady=10,
        )
        panel_izq.pack(side="left", fill="both", expand=True, padx=(0, 8))

        self.lbl_titulo_tabla = tk.Label(
            panel_izq,
            text="Ranking Ordenado (Mayor Ingreso · Desempate por Unidades)",
            bg=self.bg_card,
            fg=self.purple_dark,
            font=("Segoe UI", 11, "bold"),
        )
        self.lbl_titulo_tabla.pack(anchor="w", pady=(0, 6))

        cols = ("puesto", "plato", "precio", "unidades", "ingreso")
        self.tabla = ttk.Treeview(panel_izq, columns=cols, show="headings", height=9)
        self.tabla.heading("puesto", text="#")
        self.tabla.heading("plato", text="Plato")
        self.tabla.heading("precio", text="Precio (S/)")
        self.tabla.heading("unidades", text="Unidades")
        self.tabla.heading("ingreso", text="Ingreso (S/)")

        self.tabla.column("puesto", width=42, anchor="center")
        self.tabla.column("plato", width=155, anchor="w")
        self.tabla.column("precio", width=82, anchor="center")
        self.tabla.column("unidades", width=80, anchor="center")
        self.tabla.column("ingreso", width=92, anchor="center")
        self.tabla.pack(fill="both", expand=True)

        panel_der = tk.Frame(
            cuerpo,
            bg=self.bg_card,
            highlightbackground=self.border_color,
            highlightthickness=1,
            padx=10,
            pady=10,
        )
        panel_der.pack(side="right", fill="both", expand=True, padx=(8, 0))

        tk.Label(
            panel_der,
            text="Gráfico de Ingresos por Plato (S/)",
            bg=self.bg_card,
            fg=self.purple_dark,
            font=("Segoe UI", 11, "bold"),
        ).pack(anchor="w", pady=(0, 6))

        self.canvas_grafico = tk.Canvas(
            panel_der,
            bg="#fdfaff",
            highlightbackground=self.bg_soft,
            highlightthickness=1,
        )
        self.canvas_grafico.pack(fill="both", expand=True)
        self.canvas_grafico.bind("<Configure>", lambda _e: self.dibujar_grafico())

    def _armar_pestana_busqueda(self):
        superior = tk.Frame(self.tab_busqueda, bg=self.bg_main)
        superior.pack(fill="x", pady=(6, 12))

        card_busq = tk.Frame(
            superior,
            bg=self.bg_card,
            highlightbackground=self.border_color,
            highlightthickness=1,
            padx=16,
            pady=14,
        )
        card_busq.pack(side="left", fill="both", expand=True, padx=(0, 8))

        tk.Label(
            card_busq,
            text="4a. Búsqueda Secuencial por Nombre de Plato",
            bg=self.bg_card,
            fg=self.purple_dark,
            font=("Segoe UI", 11, "bold"),
        ).pack(anchor="w")

        fila_inp = tk.Frame(card_busq, bg=self.bg_card)
        fila_inp.pack(fill="x", pady=(8, 6))

        self.entry_buscar = tk.Entry(
            fila_inp,
            font=("Segoe UI", 10),
            bg="#fdf8ff",
            fg=self.text_dark,
            relief="solid",
            bd=1,
        )
        self.entry_buscar.insert(0, "Chairo")
        self.entry_buscar.pack(side="left", fill="x", expand=True, padx=(0, 8), ipady=4)

        self.btn_buscar_anim = BotonMovil(
            fila_inp,
            texto="Buscar",
            comando=self.ejecutar_busqueda_nombre,
            ancho=105,
            alto=34,
            bg_padre=self.bg_card,
            color_normal=self.purple_dark,
            color_hover=self.pink_accent,
            icono="⌕",
        )
        self.btn_buscar_anim.pack(side="left", padx=(0, 4))

        self.btn_ceviche_anim = BotonMovil(
            fila_inp,
            texto="'Ceviche'",
            comando=lambda: self.probar_nombre_rapido("Ceviche"),
            ancho=105,
            alto=34,
            bg_padre=self.bg_card,
            color_normal="#b85b8a",
            color_hover=self.purple_mid,
            icono="✿",
        )
        self.btn_ceviche_anim.pack(side="left")

        self.lbl_res_nombre = tk.Label(
            card_busq,
            text="",
            bg=self.bg_card,
            fg=self.text_dark,
            font=("Segoe UI", 10),
            justify="left",
        )
        self.lbl_res_nombre.pack(anchor="w", pady=(4, 10))

        tk.Label(
            card_busq,
            text="4b. Primer Plato del Ranking con Ingreso < S/ 250",
            bg=self.bg_card,
            fg=self.purple_dark,
            font=("Segoe UI", 11, "bold"),
        ).pack(anchor="w")

        self.lbl_res_menor250 = tk.Label(
            card_busq,
            text="",
            bg=self.pink_soft,
            fg=self.purple_dark,
            font=("Segoe UI", 10, "bold"),
            padx=10,
            pady=8,
            justify="left",
        )
        self.lbl_res_menor250.pack(fill="x", pady=(6, 0))

        card_esf = tk.Frame(
            superior,
            bg=self.bg_card,
            highlightbackground=self.border_color,
            highlightthickness=1,
            padx=16,
            pady=14,
        )
        card_esf.pack(side="right", fill="both", expand=True, padx=(8, 0))

        tk.Label(
            card_esf,
            text="5. Comparación de Escenarios (Burbuja con Bandera)",
            bg=self.bg_card,
            fg=self.purple_dark,
            font=("Segoe UI", 11, "bold"),
        ).pack(anchor="w", pady=(0, 8))

        cols_e = ("esc", "pasadas", "comp", "interc")
        self.tabla_esc = ttk.Treeview(card_esf, columns=cols_e, show="headings", height=4)
        self.tabla_esc.heading("esc", text="Escenario")
        self.tabla_esc.heading("pasadas", text="Pasadas")
        self.tabla_esc.heading("comp", text="Comparaciones")
        self.tabla_esc.heading("interc", text="Intercambios")

        self.tabla_esc.column("esc", width=165, anchor="w")
        self.tabla_esc.column("pasadas", width=75, anchor="center")
        self.tabla_esc.column("comp", width=105, anchor="center")
        self.tabla_esc.column("interc", width=95, anchor="center")
        self.tabla_esc.pack(fill="both", expand=True)

        self.lbl_metrica_actual = tk.Label(
            card_esf,
            text="",
            bg=self.bg_soft,
            fg=self.purple_dark,
            font=("Segoe UI", 10, "bold"),
            padx=10,
            pady=8,
        )
        self.lbl_metrica_actual.pack(fill="x", pady=(10, 0))

    def _armar_pestana_interpretacion(self):
        marco = tk.Frame(
            self.tab_interpretacion,
            bg=self.bg_card,
            highlightbackground=self.border_color,
            highlightthickness=1,
            padx=20,
            pady=16,
        )
        marco.pack(fill="both", expand=True, pady=6)

        tk.Label(
            marco,
            text="6. Interpretación de Resultados — Negocio y Eficiencia Algorítmica",
            bg=self.bg_card,
            fg=self.purple_dark,
            font=("Segoe UI", 12, "bold"),
        ).pack(anchor="w", pady=(0, 10))

        texto_interp = (
            "1) Rentabilidad vs. Volumen en el Comedor:\n"
            "El plato más vendido en unidades es la Sopa de quinua (70 unidades), pero su bajo precio unitario (S/ 4) "
            "hace que sume S/ 280 y ocupe el puesto 6 del ranking, por debajo del ingreso promedio semanal (S/ 313.75). "
            "En cambio, el Lomo saltado lidera con S/ 500 (S/ 10 × 50 unidades), aportando casi una quinta parte de los "
            "S/ 2510 totales. El Cuy chactado tiene el precio más alto (S/ 25), pero su baja venta (8 unidades) lo deja "
            "último con S/ 200. En los empates de ingreso (S/ 360 entre Ají de gallina y Pollo broaster; S/ 300 entre "
            "Chairo y Trucha frita), el criterio de mayor cantidad de unidades prioriza al plato de mayor rotación.\n\n"
            "2) Comportamiento de la Burbuja con Bandera y Búsqueda Secuencial:\n"
            "En el escenario original, el algoritmo realiza 5 pasadas, 25 comparaciones y 15 intercambios, deteniéndose "
            "antes del límite teórico de 7 pasadas al no haber más cambios. En el mejor caso (ya ordenado) termina en "
            "1 sola pasada con 7 comparaciones y 0 intercambios, mientras que en el peor caso (invertido) alcanza "
            "7 pasadas, 28 comparaciones y 28 intercambios. Por su parte, la búsqueda secuencial del primer plato con "
            "ingreso menor a S/ 250 encuentra a Tallarin saltado (S/ 210) en el puesto 7 tras revisar los platos más "
            "rentables ubicados al inicio del ranking."
        )

        txt = tk.Text(
            marco,
            wrap="word",
            bg="#fdfaff",
            fg=self.text_dark,
            font=("Segoe UI", 10),
            relief="flat",
            padx=12,
            pady=10,
        )
        txt.insert("1.0", texto_interp)
        txt.config(state="disabled")
        txt.pack(fill="both", expand=True)

    def _obtener_datos_escenario(self, nombre_escenario):
        p_ord, pr_ord, u_ord, ing_ord, pas, comp, inter = burbuja_con_bandera(
            self.platos_base, self.precios_base, self.unidades_base, self.ingresos_base
        )

        if nombre_escenario == "Original (Enunciado)":
            return p_ord, pr_ord, u_ord, ing_ord, pas, comp, inter
        if nombre_escenario == "Mejor caso (Ya ordenado)":
            _, _, _, _, pas_b, comp_b, inter_b = burbuja_con_bandera(p_ord, pr_ord, u_ord, ing_ord)
            return p_ord, pr_ord, u_ord, ing_ord, pas_b, comp_b, inter_b

        p_inv = list(reversed(p_ord))
        pr_inv = list(reversed(pr_ord))
        u_inv = list(reversed(u_ord))
        ing_inv = list(reversed(ing_ord))
        _, _, _, _, pas_w, comp_w, inter_w = burbuja_con_bandera(p_inv, pr_inv, u_inv, ing_inv)
        return p_ord, pr_ord, u_ord, ing_ord, pas_w, comp_w, inter_w

    def cargar_escenario(self, nombre_escenario):
        if self.anim_timer is not None:
            self.root.after_cancel(self.anim_timer)
            self.anim_timer = None
            self.animando_burbuja = False

        self.escenario_actual = nombre_escenario
        p, pr, u, ing, pas, comp, inter = self._obtener_datos_escenario(nombre_escenario)
        self.ranking_actual = (p, pr, u, ing)

        self.lbl_titulo_tabla.config(text=f"Ranking Ordenado — {nombre_escenario}")
        self._llenar_tabla_ranking(p, pr, u, ing, resalte=None)

        ingreso_total = sum(self.ingresos_base)
        promedio = ingreso_total / len(self.ingresos_base)
        superan_prom = sum(1 for m in self.ingresos_base if m > promedio)
        unidades_tot = sum(self.unidades_base)
        idx_max_u = max(range(len(self.unidades_base)), key=lambda k: self.unidades_base[k])

        self.lbl_total.config(text=f"S/ {ingreso_total}")
        self.lbl_prom.config(text=f"S/ {promedio:.2f}")
        self.lbl_sup.config(text=f"{superan_prom} platos")
        self.lbl_unid.config(text=f"{unidades_tot} unid.")
        self.lbl_masv.config(text=f"{self.platos_base[idx_max_u]} ({self.unidades_base[idx_max_u]})")

        for item in self.tabla_esc.get_children():
            self.tabla_esc.delete(item)

        for esc_op in ["Original (Enunciado)", "Mejor caso (Ya ordenado)", "Peor caso (Invertido)"]:
            _, _, _, _, p_s, c_s, i_s = self._obtener_datos_escenario(esc_op)
            self.tabla_esc.insert("", "end", values=(esc_op, p_s, c_s, i_s))

        self.lbl_metrica_actual.config(
            text=f"Activo [{nombre_escenario}] -> Pasadas: {pas} | Comparaciones: {comp} | Intercambios: {inter}"
        )

        idx_m, plato_m, ing_m = busqueda_secuencial_menor_250(p, ing)
        if idx_m != -1:
            self.lbl_res_menor250.config(
                text=f"Primer plato con ingreso < S/ 250: {plato_m} (Puesto #{idx_m + 1} · Ingreso: S/ {ing_m})"
            )
        else:
            self.lbl_res_menor250.config(text="Ningún plato tiene ingreso menor a S/ 250.")

        self.ejecutar_busqueda_nombre()
        self.dibujar_grafico(resalte=None)

    def _llenar_tabla_ranking(self, p, pr, u, ing, resalte=None):
        for item in self.tabla.get_children():
            self.tabla.delete(item)

        for idx in range(len(p)):
            if resalte is not None and idx in resalte:
                tag = "activo"
            else:
                tag = "par" if idx % 2 == 0 else "impar"
            self.tabla.insert(
                "",
                "end",
                values=(idx + 1, p[idx], f"S/ {pr[idx]}", u[idx], f"S/ {ing[idx]}"),
                tags=(tag,),
            )
        self.tabla.tag_configure("par", background="#ffffff")
        self.tabla.tag_configure("impar", background="#faf4ff")
        self.tabla.tag_configure("activo", background=self.pink_soft, foreground=self.purple_dark)

    def iniciar_animacion_burbuja(self):
        if self.animando_burbuja:
            return
        self.animando_burbuja = True

        # Partimos del estado inicial del escenario elegido para animar paso a paso
        p_ord, pr_ord, u_ord, ing_ord, _, _, _ = burbuja_con_bandera(
            self.platos_base, self.precios_base, self.unidades_base, self.ingresos_base
        )
        if self.escenario_actual == "Mejor caso (Ya ordenado)":
            p_cur, pr_cur, u_cur, ing_cur = list(p_ord), list(pr_ord), list(u_ord), list(ing_ord)
        elif self.escenario_actual == "Peor caso (Invertido)":
            p_cur = list(reversed(p_ord))
            pr_cur = list(reversed(pr_ord))
            u_cur = list(reversed(u_ord))
            ing_cur = list(reversed(ing_ord))
        else:
            p_cur = list(self.platos_base)
            pr_cur = list(self.precios_base)
            u_cur = list(self.unidades_base)
            ing_cur = list(self.ingresos_base)

        pasos = []
        n = len(ing_cur)
        pasada = 0
        bandera = True
        i = 0
        while i < n - 1 and bandera:
            bandera = False
            pasada += 1
            for j in range(n - 1 - i):
                debe = (ing_cur[j] < ing_cur[j + 1]) or (
                    ing_cur[j] == ing_cur[j + 1] and u_cur[j] < u_cur[j + 1]
                )
                if debe:
                    p_cur[j], p_cur[j + 1] = p_cur[j + 1], p_cur[j]
                    pr_cur[j], pr_cur[j + 1] = pr_cur[j + 1], pr_cur[j]
                    u_cur[j], u_cur[j + 1] = u_cur[j + 1], u_cur[j]
                    ing_cur[j], ing_cur[j + 1] = ing_cur[j + 1], ing_cur[j]
                    bandera = True
                    pasos.append(
                        (
                            list(p_cur),
                            list(pr_cur),
                            list(u_cur),
                            list(ing_cur),
                            (j, j + 1),
                            f"Pasada {pasada}: intercambio entre #{j + 1} y #{j + 2}",
                        )
                    )
            i += 1

        if not pasos:
            self.animando_burbuja = False
            self.cargar_escenario(self.escenario_actual)
            return

        def reproducir(idx_paso):
            if idx_paso >= len(pasos):
                self.animando_burbuja = False
                self.anim_timer = None
                self.cargar_escenario(self.escenario_actual)
                return
            p_s, pr_s, u_s, ing_s, par_res, desc = pasos[idx_paso]
            self.lbl_titulo_tabla.config(text=desc)
            self._llenar_tabla_ranking(p_s, pr_s, u_s, ing_s, resalte=par_res)
            self.dibujar_grafico(datos_custom=(p_s, ing_s), resalte=par_res)
            self.anim_timer = self.root.after(260, lambda: reproducir(idx_paso + 1))

        reproducir(0)

    def probar_nombre_rapido(self, nombre):
        self.entry_buscar.delete(0, "end")
        self.entry_buscar.insert(0, nombre)
        self.ejecutar_busqueda_nombre()

    def ejecutar_busqueda_nombre(self):
        if not hasattr(self, "ranking_actual"):
            return
        p, _, _, ing = self.ranking_actual
        nombre = self.entry_buscar.get()
        if not nombre.strip():
            self.lbl_res_nombre.config(text="Ingresa un nombre de plato para buscar.", fg=self.text_muted)
            return

        puesto = busqueda_secuencial_nombre(p, nombre)
        if puesto != -1:
            self.lbl_res_nombre.config(
                text=f"✔ '{nombre.strip()}' encontrado en el puesto #{puesto} del ranking (Ingreso: S/ {ing[puesto - 1]}).",
                fg="#2e6f40",
            )
        else:
            self.lbl_res_nombre.config(
                text=f"✘ '{nombre.strip()}' no se encuentra en la lista de platos del comedor.",
                fg=self.pink_accent,
            )

    def dibujar_grafico(self, datos_custom=None, resalte=None):
        if not hasattr(self, "ranking_actual"):
            return
        self.canvas_grafico.delete("all")

        ancho = self.canvas_grafico.winfo_width()
        alto = self.canvas_grafico.winfo_height()
        if ancho < 80 or alto < 80:
            return

        if datos_custom is None:
            p, _, _, ing = self.ranking_actual
        else:
            p, ing = datos_custom

        n = len(ing)
        max_val = max(ing) if ing else 1
        promedio = sum(self.ingresos_base) / len(self.ingresos_base)

        margen_izq = 42
        margen_der = 16
        margen_sup = 24
        margen_inf = 56

        area_w = max(ancho - margen_izq - margen_der, 100)
        area_h = max(alto - margen_sup - margen_inf, 60)
        base_y = margen_sup + area_h

        self.canvas_grafico.create_line(
            margen_izq, base_y, ancho - margen_der, base_y, fill=self.purple_dark, width=2
        )

        y_prom = base_y - (promedio / max_val) * area_h
        self.canvas_grafico.create_line(
            margen_izq, y_prom, ancho - margen_der, y_prom, fill=self.pink_accent, width=2, dash=(5, 4)
        )
        self.canvas_grafico.create_text(
            ancho - margen_der - 4,
            y_prom - 9,
            text=f"Prom: S/ {promedio:.1f}",
            anchor="e",
            fill=self.pink_accent,
            font=("Segoe UI", 8, "bold"),
        )

        colores_barra = ["#8e6bb0", "#644b74", "#b589d6", "#d97aa8", "#9e7bb5", "#7a5c96", "#e295b8", "#6d5282"]
        espacio_por_barra = area_w / n
        ancho_barra = max(espacio_por_barra * 0.62, 14)

        for i in range(n):
            x_centro = margen_izq + espacio_por_barra * (i + 0.5)
            x0 = x_centro - ancho_barra / 2
            x1 = x_centro + ancho_barra / 2
            h_barra = (ing[i] / max_val) * area_h
            y0 = base_y - h_barra

            if resalte is not None and i in resalte:
                color = self.pink_accent
            else:
                color = colores_barra[i % len(colores_barra)]

            self.canvas_grafico.create_rectangle(x0, y0, x1, base_y, fill=color, outline="")
            self.canvas_grafico.create_text(
                x_centro,
                y0 - 8,
                text=f"{ing[i]}",
                fill=self.purple_dark,
                font=("Segoe UI", 8, "bold"),
            )

            etiqueta = p[i].split()[0][:8]
            self.canvas_grafico.create_text(
                x_centro,
                base_y + 14,
                text=etiqueta,
                fill=self.text_dark,
                font=("Segoe UI", 8),
            )


if __name__ == "__main__":
    ventana = tk.Tk()
    app = ComedorAnimadoApp(ventana)
    ventana.mainloop()
