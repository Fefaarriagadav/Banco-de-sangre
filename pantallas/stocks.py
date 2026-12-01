import sqlite3
from datetime import datetime
from tkinter import ttk
from zoneinfo import ZoneInfo

import customtkinter as ctk

from servicios.vencimientos import (
    ZONA_HORARIA,
    consultar_stock_detallado,
)


def mostrar_stocks(pantalla):

    # Evitar acumular pantallas y temporizadores anteriores.
    anterior = getattr(pantalla, "_pantalla_stocks", None)

    if anterior is not None and anterior.winfo_exists():
        anterior.destroy()

    # --------------------------------------------------
    # CONTENEDOR PRINCIPAL
    # --------------------------------------------------

    frame = ctk.CTkFrame(
        pantalla,
        fg_color="#F1F5F9",
        corner_radius=0
    )

    frame.place(
        relx=0,
        rely=0,
        relwidth=1,
        relheight=1
    )

    pantalla._pantalla_stocks = frame

    # --------------------------------------------------
    # ESTILO DE LAS TABLAS
    # --------------------------------------------------

    estilo = ttk.Style(frame)
    estilo.theme_use("clam")

    estilo.configure(
        "Stocks.Treeview",
        background="#FFFFFF",
        fieldbackground="#FFFFFF",
        foreground="#1E293B",
        rowheight=36,
        font=("Arial", 12),
        borderwidth=0,
        relief="flat",
    )

    estilo.configure(
        "Stocks.Treeview.Heading",
        background="#193653",
        foreground="#FFFFFF",
        font=("Arial", 12, "bold"),
        padding=(8, 12),
        relief="flat",
    )

    estilo.map(
        "Stocks.Treeview",
        background=[
            ("selected", "#2563EB")
        ],
        foreground=[
            ("selected", "#FFFFFF")
        ],
    )

    estilo.map(
        "Stocks.Treeview.Heading",
        background=[
            ("active", "#244D70")
        ],
        foreground=[
            ("active", "#FFFFFF")
        ],
    )

    # --------------------------------------------------
    # TÍTULO Y RESUMEN
    # --------------------------------------------------

    encabezado = ctk.CTkFrame(
        frame,
        fg_color="transparent"
    )

    encabezado.pack(
        fill="x",
        padx=25,
        pady=(18, 8)
    )

    ctk.CTkLabel(
        encabezado,
        text="Stocks disponibles",
        font=("Arial", 28, "bold"),
        text_color="#193653"
    ).pack(pady=(0, 5))

    resumen = ctk.CTkLabel(
        encabezado,
        text="Consultando inventario...",
        font=("Arial", 14),
        text_color="#475569"
    )

    resumen.pack()

    # --------------------------------------------------
    # CONTENIDO: DOS PANELES
    # --------------------------------------------------

    contenido = ctk.CTkFrame(
        frame,
        fg_color="transparent"
    )

    contenido.pack(
        fill="both",
        expand=True,
        padx=20,
        pady=10
    )

    contenido.grid_columnconfigure(
        0,
        weight=3,
        uniform="stock"
    )

    contenido.grid_columnconfigure(
        1,
        weight=2,
        uniform="stock"
    )

    contenido.grid_rowconfigure(
        0,
        weight=1
    )

    # --------------------------------------------------
    # PANEL IZQUIERDO
    # --------------------------------------------------

    izquierda = ctk.CTkFrame(
        contenido,
        fg_color="#FFFFFF",
        corner_radius=14,
        border_width=1,
        border_color="#DCE4EE"
    )

    izquierda.grid(
        row=0,
        column=0,
        sticky="nsew",
        padx=(0, 8),
        pady=2
    )

    # --------------------------------------------------
    # PANEL DERECHO
    # --------------------------------------------------

    derecha = ctk.CTkFrame(
        contenido,
        fg_color="#FFFFFF",
        corner_radius=14,
        border_width=1,
        border_color="#DCE4EE"
    )

    derecha.grid(
        row=0,
        column=1,
        sticky="nsew",
        padx=(8, 0),
        pady=2
    )

    # --------------------------------------------------
    # FUNCIÓN PARA CREAR TABLAS
    # --------------------------------------------------

    def crear_tabla(contenedor, columnas, alto):

        caja = ctk.CTkFrame(
            contenedor,
            fg_color="#FFFFFF",
            corner_radius=8
        )

        caja.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=8
        )

        caja.grid_columnconfigure(0, weight=1)
        caja.grid_rowconfigure(0, weight=1)

        tabla = ttk.Treeview(
            caja,
            columns=[
                clave for clave, titulo, ancho in columnas
            ],
            show="headings",
            height=alto,
            style="Stocks.Treeview",
            selectmode="browse"
        )

        for clave, titulo, ancho in columnas:

            tabla.heading(
                clave,
                text=titulo
            )

            tabla.column(
                clave,
                width=ancho,
                minwidth=75,
                anchor="center",
                stretch=True
            )

        # Colores alternados para facilitar la lectura.
        tabla.tag_configure(
            "fila_par",
            background="#FFFFFF",
            foreground="#1E293B"
        )

        tabla.tag_configure(
            "fila_impar",
            background="#EFF4F9",
            foreground="#1E293B"
        )

        vertical = ttk.Scrollbar(
            caja,
            orient="vertical",
            command=tabla.yview
        )

        horizontal = ttk.Scrollbar(
            caja,
            orient="horizontal",
            command=tabla.xview
        )

        tabla.configure(
            yscrollcommand=vertical.set,
            xscrollcommand=horizontal.set
        )

        tabla.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        vertical.grid(
            row=0,
            column=1,
            sticky="ns"
        )

        horizontal.grid(
            row=1,
            column=0,
            sticky="ew"
        )

        return tabla

    # --------------------------------------------------
    # PANEL IZQUIERDO: TOTALES
    # --------------------------------------------------

    ctk.CTkLabel(
        izquierda,
        text="Totales por tipo de sangre",
        font=("Arial", 19, "bold"),
        text_color="#193653"
    ).pack(pady=(15, 2))

    ctk.CTkLabel(
        izquierda,
        text="Unidades liberadas y disponibles para despacho",
        font=("Arial", 13),
        text_color="#64748B"
    ).pack(pady=(0, 5))

    tabla_totales = crear_tabla(
        izquierda,
        [
            ("grupo", "Grupo sanguíneo", 140),
            ("rh", "Factor Rh", 90),
            ("unidades", "Unidades disponibles", 170),
            ("litros", "Litros disponibles", 150),
            ("vencimiento", "Próximo vencimiento", 175),
        ],
        alto=8
    )

    # --------------------------------------------------
    # PANEL IZQUIERDO: DETALLE DE UNIDADES
    # --------------------------------------------------

    ctk.CTkLabel(
        izquierda,
        text="Detalle de unidades disponibles",
        font=("Arial", 19, "bold"),
        text_color="#193653"
    ).pack(pady=(15, 2))

    ctk.CTkLabel(
        izquierda,
        text="Información individual de cada bolsa liberada",
        font=("Arial", 13),
        text_color="#64748B"
    ).pack(pady=(0, 5))

    tabla_unidades = crear_tabla(
        izquierda,
        [
            ("id", "ID unidad", 100),
            ("grupo", "Grupo sanguíneo", 150),
            ("rh", "Factor Rh", 90),
            ("litros", "Litros", 100),
            ("extraccion", "Fecha de extracción", 170),
            ("vencimiento", "Fecha de vencimiento", 175),
        ],
        alto=6
    )

    # --------------------------------------------------
    # PANEL DERECHO: STOCK EN REVISIÓN
    # --------------------------------------------------

    ctk.CTkLabel(
        derecha,
        text="Stock en revisión",
        font=("Arial", 19, "bold"),
        text_color="#193653"
    ).pack(pady=(15, 2))

    ctk.CTkLabel(
        derecha,
        text="Unidades pendientes · No disponibles para despacho",
        font=("Arial", 13),
        text_color="#64748B",
        wraplength=450
    ).pack(pady=(0, 5))

    tabla_revision = crear_tabla(
        derecha,
        [
            ("id", "ID unidad", 105),
            ("sangre", "Sangre / Rh", 120),
            ("estado", "Situación", 190),
            ("vencimiento", "Vencimiento", 145),
        ],
        alto=14
    )

    # --------------------------------------------------
    # PIE DE PANTALLA
    # --------------------------------------------------

    pie = ctk.CTkLabel(
        frame,
        text="",
        font=("Arial", 12),
        text_color="#64748B"
    )

    pie.pack(pady=(0, 5))

    # --------------------------------------------------
    # FUNCIONES AUXILIARES
    # --------------------------------------------------

    def formatear_fecha(valor):

        if not valor:
            return "—"

        try:
            fecha = datetime.strptime(
                str(valor)[:10],
                "%Y-%m-%d"
            )

            return fecha.strftime("%d-%m-%Y")

        except ValueError:
            return str(valor)

    def limpiar_tablas():

        for tabla in (
            tabla_totales,
            tabla_unidades,
            tabla_revision
        ):

            for item in tabla.get_children():
                tabla.delete(item)

    def insertar_fila(tabla, valores, indice):

        etiqueta = (
            "fila_par"
            if indice % 2 == 0
            else "fila_impar"
        )

        tabla.insert(
            "",
            "end",
            values=valores,
            tags=(etiqueta,)
        )

    # --------------------------------------------------
    # ACTUALIZAR INVENTARIO
    # --------------------------------------------------

    def refrescar():

        try:
            datos = consultar_stock_detallado()

        except (
            sqlite3.Error,
            ValueError,
            RuntimeError,
            KeyError,
            TypeError
        ):

            limpiar_tablas()

            resumen.configure(
                text="No fue posible consultar el inventario.",
                text_color="#DC2626"
            )

            pie.configure(
                text="Se volverá a intentar automáticamente."
            )

            return

        limpiar_tablas()

        # Totales por grupo y factor Rh.
        for indice, total in enumerate(datos["totales"]):

            insertar_fila(
                tabla_totales,
                (
                    total["grupo"],
                    total["rh"],
                    total["unidades"],
                    f'{total["litros"]:.2f}',
                    formatear_fecha(
                        total["proximo_vencimiento"]
                    ),
                ),
                indice
            )

        # Detalle de unidades disponibles.
        for indice, unidad in enumerate(datos["unidades"]):

            insertar_fila(
                tabla_unidades,
                (
                    unidad["ID"],
                    unidad["GRUPO"],
                    unidad["RH"],
                    f'{(unidad["CANTIDAD"] or 0) / 1000:.2f}',
                    formatear_fecha(
                        unidad["EXTRACCION"]
                    ),
                    formatear_fecha(
                        unidad["VENCIMIENTO"]
                    ),
                ),
                indice
            )

        # Unidades en revisión.
        for indice, unidad in enumerate(
            datos.get("revision", [])
        ):

            situacion = (
                unidad["ESTADO_LABORATORIO"]
                if unidad["ESTADO"] == "Disponible"
                else unidad["ESTADO"]
            )

            insertar_fila(
                tabla_revision,
                (
                    unidad["ID"],
                    f'{unidad["GRUPO"]}{unidad["RH"]}',
                    situacion,
                    formatear_fecha(
                        unidad["VENCIMIENTO"]
                    ),
                ),
                indice
            )

        # Resumen general.
        cantidad = len(datos["unidades"])

        litros = sum(
            total["litros"]
            for total in datos["totales"]
        )

        en_revision = len(
            datos.get("revision", [])
        )

        resumen.configure(
            text=(
                f"Total disponible: {cantidad} unidades"
                f"  |  {litros:.2f} litros"
                f"  |  En revisión: {en_revision} unidades"
            ),
            text_color="#334155"
        )

        # Hora de actualización.
        hora = datetime.now(
            ZoneInfo(ZONA_HORARIA)
        ).strftime("%d-%m-%Y %H:%M:%S")

        pie.configure(
            text=f"Última actualización: {hora}"
        )

    # --------------------------------------------------
    # BOTÓN DE ACTUALIZACIÓN
    # --------------------------------------------------

    ctk.CTkButton(
        frame,
        text="Actualizar inventario",
        command=refrescar,
        fg_color="#C62828",
        hover_color="#A61F1F",
        text_color="#FFFFFF",
        font=("Arial", 14, "bold"),
        height=40,
        width=220,
        corner_radius=8
    ).pack(pady=(0, 12))

    # --------------------------------------------------
    # ACTUALIZACIÓN AUTOMÁTICA
    # --------------------------------------------------

    tarea = None
    ultimo_minuto = None

    def ciclo():

        nonlocal tarea, ultimo_minuto

        if not frame.winfo_exists():
            return

        minuto = datetime.now(
            ZoneInfo(ZONA_HORARIA)
        ).strftime("%Y-%m-%d %H:%M %z")

        if minuto != ultimo_minuto:

            refrescar()
            ultimo_minuto = minuto

        tarea = frame.after(
            60_000,
            ciclo
        )

    def cancelar(event):

        nonlocal tarea

        if event.widget == frame and tarea is not None:

            try:
                frame.after_cancel(tarea)
            except Exception:
                pass

            tarea = None

    frame.bind(
        "<Destroy>",
        cancelar,
        add="+"
    )

    ciclo()
