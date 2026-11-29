import sqlite3
import customtkinter as ctk
from datetime import date
from servicios.elegibilidad import (RESULTADOS, TEMPORAL, FORMATO_FECHA, consultar_donante, guardar_resultado, describir_estado)


def inhabilitar(pantalla, id, nombre):
    # Limpia el contenido anterior antes de mostrar esta pantalla.
    for widget in pantalla.winfo_children():
        widget.destroy()

    # Crea el formulario para buscar al donante y registrar su resultado.
    frame = ctk.CTkScrollableFrame(pantalla)
    frame.pack(fill="both", expand=True, padx=25, pady=20)

    ctk.CTkLabel(frame, text="Actualizar habilitación del donante", font=("Arial", 24, "bold")).pack(pady=15)
    ctk.CTkLabel(frame, text="La evaluación médica se realiza fuera del sistema.\nAquí se registra únicamente la habilitación final del donante. Si es temporal, indique el período.", wraplength=550).pack(pady=5)

    datos = ctk.CTkLabel(frame, text="Busque un donante por su ID para continuar.", wraplength=550)
    resultado = ctk.CTkOptionMenu(frame, values=list(RESULTADOS), state="disabled", command=lambda valor: mostrar_periodo(valor == TEMPORAL))

    # Período de la inhabilitación temporal: solo se muestra cuando se elige "NO apto temporalmente".
    frame_periodo = ctk.CTkFrame(frame)
    ctk.CTkLabel(frame_periodo, text="Inicio de la restricción").grid(row=0, column=0, padx=10)
    ctk.CTkLabel(frame_periodo, text="Fin de la restricción").grid(row=0, column=1, padx=10)
    entrada_inicio = ctk.CTkEntry(frame_periodo, placeholder_text="DD-MM-AAAA", width=140)
    entrada_inicio.grid(row=1, column=0, padx=10, pady=5)
    entrada_fin = ctk.CTkEntry(frame_periodo, placeholder_text="DD-MM-AAAA", width=140)
    entrada_fin.grid(row=1, column=1, padx=10, pady=5)
    resultado.set("Seleccione")
    mensaje = ctk.CTkLabel(frame, text="", wraplength=550)

    # Busca el donante y muestra un mensaje si ocurre un error.
    try:
        donante = consultar_donante(id)
    except ValueError as error:
        informar(str(error))
        return
    except sqlite3.Error:
        informar("No se pudo consultar la base de datos. Intente nuevamente.")
        return
    mostrar_datos()
    # Habilita la selección y el guardado cuando el donante existe.
    resultado.configure(state="normal")
    resultado.set(donante["RESULTADO"] or "Seleccione")
    cargar_periodo(donante)
    guardar.configure(state="normal")
   

    def mostrar_periodo():
        # Muestra u oculta los campos de fechas debajo del selector de estado.
        if visible:
            if not entrada_inicio.get().strip():
                entrada_inicio.insert(0, date.today().strftime(FORMATO_FECHA))
            frame_periodo.pack(pady=5, after=resultado)
        else:
            frame_periodo.pack_forget()

    def cargar_periodo(donante):
        # Precarga las fechas guardadas del donante (si las tiene).
        entrada_inicio.delete(0, "end")
        entrada_fin.delete(0, "end")
        if donante["RESULTADO"] == TEMPORAL and donante["INICIO"] and donante["FIN"]:
            entrada_inicio.insert(0, date.fromisoformat(donante["INICIO"]).strftime(FORMATO_FECHA))
            entrada_fin.insert(0, date.fromisoformat(donante["FIN"]).strftime(FORMATO_FECHA))
        mostrar_periodo(donante["RESULTADO"] == TEMPORAL)

    def informar(texto, error=True):
        # Muestra mensajes de error en rojo y confirmaciones en verde.
        mensaje.configure(text=texto, text_color="red" if error else "green")

    def mostrar_datos():
        # Actualiza la pantalla con el nombre y el resultado actual del donante.
        valor = describir_estado(donante["RESULTADO"], donante["INICIO"], donante["FIN"])
        datos.configure(text=f"Donante N° {donante['ID']}: {donante['NOMBRE']} {donante['APELLIDO']}\nHabilitación actual: {valor}")
        mostrar_datos()
        # Habilita la selección y el guardado cuando el donante existe.
        resultado.configure(state="normal")
        resultado.set(donante["RESULTADO"] or "Seleccione")
        cargar_periodo(donante)
        guardar.configure(state="normal")

    def confirmar():
        valor = resultado.get()

        # Guarda el resultado médico asociado al empleado que inició sesión.
        try:
            guardar_resultado(donante["ID"], valor, id,
                              inicio=entrada_inicio.get(), fin=entrada_fin.get())
        except (ValueError, PermissionError) as error:
            informar(str(error))
            return
        except sqlite3.Error:
            informar("No se pudo guardar la habilitación. Intente nuevamente.")
            return

        # Se vuelve a consultar para mostrar exactamente lo que quedó guardado.
        donante = consultar_donante(donante["ID"])
        mostrar_datos()
        cargar_periodo(donante)
        informar("Habilitación guardada correctamente.", error=False)


    datos.pack(pady=15)
    resultado.pack(pady=10)

    guardar = ctk.CTkButton(frame, text="Guardar habilitación", command=confirmar, state="disabled")
    guardar.pack(pady=15)
    mensaje.pack(pady=10)