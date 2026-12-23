import tkinter as tk
from tkinter import ttk, messagebox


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
            return idx + 1  # Puesto (1-based)
    return -1


def busqueda_secuencial_menor_250(platos, ingresos):
    for idx, monto in enumerate(ingresos):
        if monto < 250:
            return idx, platos[idx], monto
    return -1, None, None


class ComedorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("El Menú del Comedor Universitario — Ranking & Análisis")
        self.root.geometry("1060x720")
        self.root.minsize(920, 640)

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

        # Datos base del enunciado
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

        self.configurar_estilos()
        self.construir_interfaz()
        self.cargar_escenario("Original (Enunciado)")

    def configurar_estilos(self):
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
            rowheight=28,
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
        style.map("Treeview", background=[("selected", self.pink_soft)], foreground=[("selected", self.purple_dark)])

    def construir_interfaz(self):
        # Encabezado superior
        header = tk.Frame(self.root, bg=self.purple_dark, padx=22, pady=14)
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
            text="Ordenamiento Burbuja con Bandera · Búsqueda Secuencial · Análisis de Rentabilidad",
            bg=self.purple_dark,
            fg="#f3d9fa",
            font=("Segoe UI", 10),
        ).pack(anchor="w", pady=(2, 0))

        # Barra de controles de escenario
        ctrl_bar = tk.Frame(self.root, bg=self.bg_soft, padx=20, pady=10)
        ctrl_bar.pack(fill="x")

        tk.Label(
            ctrl_bar,
            text="Escenario de prueba:",
            bg=self.bg_soft,
            fg=self.purple_dark,
            font=("Segoe UI", 10, "bold"),
        ).pack(side="left", padx=(0, 10))

        self.escenario_var = tk.StringVar(value="Original (Enunciado)")
        opciones = [
            "Original (Enunciado)",
            "Mejor caso (Ya ordenado)",
            "Peor caso (Invertido)",
        ]
        for op in opciones:
            rb = tk.Radiobutton(
                ctrl_bar,
                text=op,
                variable=self.escenario_var,
                value=op,
                command=lambda v=op: self.cargar_escenario(v),
                bg=self.bg_soft,
                fg=self.text_dark,
                selectcolor=self.pink_soft,
                activebackground=self.bg_soft,
                font=("Segoe UI", 10),
            )
            rb.pack(side="left", padx=8)

        # Pestañas principales
        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=16, pady=12)

        self.tab_ranking = tk.Frame(self.notebook, bg=self.bg_main)
        self.tab_busqueda = tk.Frame(self.notebook, bg=self.bg_main)
        self.tab_interpretacion = tk.Frame(self.notebook, bg=self.bg_main)

        self.notebook.add(self.tab_ranking, text="  Ranking & Gráfico  ")
        self.notebook.add(self.tab_busqueda, text="  Búsqueda & Esfuerzo  ")
        self.notebook.add(self.tab_interpretacion, text="  Interpretación  ")

        self.armar_pestana_ranking()
        self.armar_pestana_busqueda()
        self.armar_pestana_interpretacion()

    def crear_tarjeta_kpi(self, parent, titulo, color_borde):
        card = tk.Frame(
            parent,
            bg=self.bg_card,
            highlightbackground=color_borde,
            highlightthickness=2,
            padx=12,
            pady=8,
        )
        tk.Label(
            card,
            text=titulo,
            bg=self.bg_card,
            fg=self.text_muted,
            font=("Segoe UI", 9, "bold"),
        ).pack(anchor="w")
        lbl_val = tk.Label(
            card,
            text="—",
            bg=self.bg_card,
            fg=self.purple_dark,
            font=("Segoe UI", 13, "bold"),
        )
        lbl_val.pack(anchor="w", pady=(2, 0))
        return card, lbl_val

    def armar_pestana_ranking(self):
        # Fila de 5 tarjetas KPI
        kpi_frame = tk.Frame(self.tab_ranking, bg=self.bg_main)
        kpi_frame.pack(fill="x", pady=(6, 10))

        self.kpi_total_card, self.lbl_total = self.crear_tarjeta_kpi(kpi_frame, "INGRESO TOTAL", self.purple_mid)
        self.kpi_prom_card, self.lbl_prom = self.crear_tarjeta_kpi(kpi_frame, "PROMEDIO POR PLATO", self.purple_dark)
        self.kpi_sup_card, self.lbl_sup = self.crear_tarjeta_kpi(kpi_frame, "SUPERAN PROMEDIO", self.pink_accent)
        self.kpi_unid_card, self.lbl_unid = self.crear_tarjeta_kpi(kpi_frame, "UNIDADES TOTALES", self.purple_mid)
        self.kpi_masv_card, self.lbl_masv = self.crear_tarjeta_kpi(kpi_frame, "MÁS VENDIDO", self.pink_accent)

        for c in (self.kpi_total_card, self.kpi_prom_card, self.kpi_sup_card, self.kpi_unid_card, self.kpi_masv_card):
            c.pack(side="left", fill="both", expand=True, padx=4)

        # Cuerpo dividido: Tabla izquierda + Gráfico derecho
        cuerpo = tk.Frame(self.tab_ranking, bg=self.bg_main)
        cuerpo.pack(fill="both", expand=True)

        # Izquierda: Tabla del ranking
        panel_izq = tk.Frame(
            cuerpo,
            bg=self.bg_card,
            highlightbackground=self.border_color,
            highlightthickness=1,
            padx=10,
            pady=10,
        )
        panel_izq.pack(side="left", fill="both", expand=True, padx=(0, 8))

        tk.Label(
            panel_izq,
            text="Ranking Ordenado (Mayor Ingreso · Desempate por Unidades)",
            bg=self.bg_card,
            fg=self.purple_dark,
            font=("Segoe UI", 11, "bold"),
        ).pack(anchor="w", pady=(0, 8))

        cols = ("puesto", "plato", "precio", "unidades", "ingreso")
        self.tabla = ttk.Treeview(panel_izq, columns=cols, show="headings", height=9)
        self.tabla.heading("puesto", text="#")
        self.tabla.heading("plato", text="Plato")
        self.tabla.heading("precio", text="Precio (S/)")
        self.tabla.heading("unidades", text="Unidades")
        self.tabla.heading("ingreso", text="Ingreso (S/)")

        self.tabla.column("puesto", width=42, anchor="center")
        self.tabla.column("plato", width=150, anchor="w")
        self.tabla.column("precio", width=82, anchor="center")
        self.tabla.column("unidades", width=80, anchor="center")
        self.tabla.column("ingreso", width=92, anchor="center")

        self.tabla.pack(fill="both", expand=True)

        # Derecha: Gráfico de barras en Canvas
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
        self.canvas_grafico.bind("<Configure>", lambda e: self.dibujar_grafico())

    def armar_pestana_busqueda(self):
        superior = tk.Frame(self.tab_busqueda, bg=self.bg_main)
        superior.pack(fill="x", pady=(6, 12))

        # Tarjeta Búsqueda Secuencial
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

        btn_buscar = tk.Button(
            fila_inp,
            text="Buscar",
            command=self.ejecutar_busqueda_nombre,
            bg=self.purple_dark,
            fg="#ffffff",
            activebackground=self.purple_mid,
            activeforeground="#ffffff",
            relief="flat",
            font=("Segoe UI", 10, "bold"),
            padx=14,
            pady=4,
            cursor="hand2",
        )
        btn_buscar.pack(side="left", padx=(0, 6))

        btn_no_existe = tk.Button(
            fila_inp,
            text="Probar 'Ceviche'",
            command=lambda: self.probar_nombre_rapido("Ceviche"),
            bg=self.pink_soft,
            fg=self.purple_dark,
            activebackground="#f9d5ea",
            relief="flat",
            font=("Segoe UI", 9, "bold"),
            padx=10,
            pady=5,
            cursor="hand2",
        )
        btn_no_existe.pack(side="left")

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

        # Tarjeta Métricas de Burbuja por Escenario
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

        self.tabla_esc.column("esc", width=160, anchor="w")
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

    def armar_pestana_interpretacion(self):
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

    def obtener_datos_escenario(self, nombre_escenario):
        p_ord, pr_ord, u_ord, ing_ord, pas, comp, inter = burbuja_con_bandera(
            self.platos_base, self.precios_base, self.unidades_base, self.ingresos_base
        )

        if nombre_escenario == "Original (Enunciado)":
            return p_ord, pr_ord, u_ord, ing_ord, pas, comp, inter
        elif nombre_escenario == "Mejor caso (Ya ordenado)":
            _, _, _, _, pas_b, comp_b, inter_b = burbuja_con_bandera(
                p_ord, pr_ord, u_ord, ing_ord
            )
            return p_ord, pr_ord, u_ord, ing_ord, pas_b, comp_b, inter_b
        else:
            p_inv = list(reversed(p_ord))
            pr_inv = list(reversed(pr_ord))
            u_inv = list(reversed(u_ord))
            ing_inv = list(reversed(ing_ord))
            _, _, _, _, pas_w, comp_w, inter_w = burbuja_con_bandera(
                p_inv, pr_inv, u_inv, ing_inv
            )
            return p_ord, pr_ord, u_ord, ing_ord, pas_w, comp_w, inter_w

    def cargar_escenario(self, nombre_escenario):
        p, pr, u, ing, pas, comp, inter = self.obtener_datos_escenario(nombre_escenario)
        self.ranking_actual = (p, pr, u, ing)

        # Actualizar tabla de ranking
        for item in self.tabla.get_children():
            self.tabla.delete(item)

        for idx in range(len(p)):
            tag = "par" if idx % 2 == 0 else "impar"
            self.tabla.insert(
                "",
                "end",
                values=(idx + 1, p[idx], f"S/ {pr[idx]}", u[idx], f"S/ {ing[idx]}"),
                tags=(tag,),
            )
        self.tabla.tag_configure("par", background="#ffffff")
        self.tabla.tag_configure("impar", background="#faf4ff")

        # Estadísticas generales (basadas en las ventas semanales)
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

        # Actualizar tabla comparativa de escenarios
        for item in self.tabla_esc.get_children():
            self.tabla_esc.delete(item)

        for esc_op in ["Original (Enunciado)", "Mejor caso (Ya ordenado)", "Peor caso (Invertido)"]:
            _, _, _, _, p_s, c_s, i_s = self.obtener_datos_escenario(esc_op)
            self.tabla_esc.insert("", "end", values=(esc_op, p_s, c_s, i_s))

        self.lbl_metrica_actual.config(
            text=f"Activo [{nombre_escenario}] -> Pasadas: {pas} | Comparaciones: {comp} | Intercambios: {inter}"
        )

        # Actualizar búsqueda secuencial (b) y refrescar búsqueda (a)
        idx_m, plato_m, ing_m = busqueda_secuencial_menor_250(p, ing)
        if idx_m != -1:
            self.lbl_res_menor250.config(
                text=f"Primer plato con ingreso < S/ 250: {plato_m} (Puesto #{idx_m + 1} · Ingreso: S/ {ing_m})"
            )
        else:
            self.lbl_res_menor250.config(text="Ningún plato tiene ingreso menor a S/ 250.")

        self.ejecutar_busqueda_nombre()
        self.dibujar_grafico()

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

    def dibujar_grafico(self):
        if not hasattr(self, "ranking_actual"):
            return
        self.canvas_grafico.delete("all")

        ancho = self.canvas_grafico.winfo_width()
        alto = self.canvas_grafico.winfo_height()
        if ancho < 80 or alto < 80:
            return

        p, _, _, ing = self.ranking_actual
        n = len(ing)
        max_val = max(ing) if ing else 1
        promedio = sum(self.ingresos_base) / len(self.ingresos_base)

        margen_izq = 42
        margen_der = 16
        margen_sup = 24
        margen_inf = 56

        area_w = max(ancho - margen_izq - margen_der, 100)
        area_h = max(alto - margen_sup - margen_inf, 60)

        # Eje base
        base_y = margen_sup + area_h
        self.canvas_grafico.create_line(
            margen_izq, base_y, ancho - margen_der, base_y, fill=self.purple_dark, width=2
        )

        # Línea de promedio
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

        # Colores alternados en lila, morado y rosa pastel
        colores_barra = ["#8e6bb0", "#644b74", "#b589d6", "#d97aa8", "#9e7bb5", "#7a5c96", "#e295b8", "#6d5282"]

        espacio_por_barra = area_w / n
        ancho_barra = max(espacio_por_barra * 0.62, 14)

        for i in range(n):
            x_centro = margen_izq + espacio_por_barra * (i + 0.5)
            x0 = x_centro - ancho_barra / 2
            x1 = x_centro + ancho_barra / 2
            h_barra = (ing[i] / max_val) * area_h
            y0 = base_y - h_barra

            color = colores_barra[i % len(colores_barra)]
            self.canvas_grafico.create_rectangle(x0, y0, x1, base_y, fill=color, outline="")

            # Valor encima de la barra
            self.canvas_grafico.create_text(
                x_centro,
                y0 - 8,
                text=f"{ing[i]}",
                fill=self.purple_dark,
                font=("Segoe UI", 8, "bold"),
            )

            # Etiqueta corta abajo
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
    app = ComedorApp(ventana)
    ventana.mainloop()
