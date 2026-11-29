import sqlite3
import customtkinter as ctk
from datetime import date
from servicios.elegibilidad import (RESULTADOS, TEMPORAL, FORMATO_FECHA, consultar_donante, guardar_resultado_donante, describir_estado)


def inhabilitar(pantalla, id,volver_login):

    # Crea el formulario para buscar al donante y registrar su resultado.
    frame_actual = ctk.CTkScrollableFrame(pantalla)
    frame_actual.pack(fill="both", expand=True, padx=25, pady=20)


    ctk.CTkLabel(frame_actual, text="Actualizar habilitación del donante", font=("Arial", 24, "bold")).pack(pady=15)
    ctk.CTkLabel(frame_actual, text="La evaluación médica se realiza fuera del sistema.\nAquí se registra únicamente la inhabilitación voluntaria del donante. Si es temporal, indique el período.", wraplength=550).pack(pady=5)

    datos = ctk.CTkLabel(frame_actual, wraplength=550)
    resultado = ctk.CTkOptionMenu(frame_actual, values=["Donante NO apto temporalmente", "Donante NO apto PERMANENTEMENTE"], state="disabled", command=lambda valor: mostrar_periodo(valor == TEMPORAL))

    # Período de la inhabilitación temporal: solo se muestra cuando se elige "NO apto temporalmente".
    frame_periodo = ctk.CTkFrame(frame_actual, fg_color="transparent")
    ctk.CTkLabel(frame_periodo, text="Inicio de la restricción").grid(row=0, column=0, padx=10)
    ctk.CTkLabel(frame_periodo, text="Fin de la restricción").grid(row=0, column=1, padx=10)
    entrada_inicio = ctk.CTkEntry(frame_periodo, placeholder_text="DD-MM-AAAA", width=140)
    entrada_inicio.grid(row=1, column=0, padx=10, pady=5)
    entrada_fin = ctk.CTkEntry(frame_periodo, placeholder_text="DD-MM-AAAA", width=140)
    entrada_fin.grid(row=1, column=1, padx=10, pady=5)
    resultado.set("Seleccione")
    mensaje = ctk.CTkLabel(frame_actual, text="", wraplength=550)
    

    # Guarda los datos del donante seleccionado y el ID con el que se buscó.
    donante_actual = None

    def mostrar_periodo(visible):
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
        valor = describir_estado(donante_actual["RESULTADO"], donante_actual["INICIO"], donante_actual["FIN"])
        datos.configure(text=f"Donante N° {donante_actual['ID']}: {donante_actual['NOMBRE']} {donante_actual['APELLIDO']}\nHabilitación actual: {valor}")

    def buscar():
        nonlocal donante_actual

        # Busca el donante y muestra un mensaje si ocurre un error.
        try:
            donante = consultar_donante(id)
        except ValueError as error:
            informar(str(error))
            return
        except sqlite3.Error:
            informar("No se pudo consultar la base de datos. Intente nuevamente.")
            return

        donante_actual = donante
        mostrar_datos()
        # Habilita la selección y el guardado cuando el donante existe.
        resultado.configure(state="normal")
        resultado.set(donante["RESULTADO"] or "Seleccione")
        cargar_periodo(donante)
        guardar.configure(state="normal")

    def confirmar():
            nonlocal donante_actual, id
            # Comprueba que haya una búsqueda válida y que el ID no haya cambiado.
            if donante_actual is None:
                informar("Busque un donante antes de guardar.")
                return
    
            valor = resultado.get()
    
            # Guarda el resultado médico asociado al donante que inició sesión.
            try:
                guardar_resultado_donante(id, valor,
                                  inicio=entrada_inicio.get(), fin=entrada_fin.get())
            except (ValueError, PermissionError) as error:
                informar(str(error))
                return
            except sqlite3.Error:
                informar("No se pudo guardar la habilitación. Intente nuevamente.")
                return
    
            # Se vuelve a consultar para mostrar exactamente lo que quedó guardado.
            donante_actual = consultar_donante(donante_actual["ID"])
            mostrar_datos()
            cargar_periodo(donante_actual)
            informar("Habilitación guardada correctamente.", error=False)

    # Agrega los controles del formulario y conecta eventos del campo de ID.
    datos.pack(pady=15)
    resultado.pack(pady=10)

    guardar = ctk.CTkButton(frame_actual, text="Guardar habilitación", command=confirmar, state="disabled")
    guardar.pack(pady=15)
    mensaje.pack(pady=10)

    buscar()

    def volver():
        frame_actual.destroy()
        volver_login()
        
    boton_volver = ctk.CTkButton(frame_actual, text="Volver", command = lambda:volver(), fg_color="red", hover_color="dimgray", width=100, height=25)
    boton_volver.pack(pady=20)

    pantalla.mainloop() #mantiene la aplicación abierta 
    