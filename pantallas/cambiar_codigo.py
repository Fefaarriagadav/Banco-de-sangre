import customtkinter as ctk
import sqlite3
from datos.configuracion import RUTA_BD

from servicios.elegibilidad import cambio_codigo_donante

def cambio_codigo(pantalla, rol, empleado_id):
    if rol != "Enfermero":
        from tkinter import messagebox
        messagebox.showerror("Acceso denegado", "No tiene autorización para registrar donaciones.")
        return
    frame_adonacion = ctk.CTkFrame(pantalla)
    frame_adonacion.place(relx=0,rely=0,relheight=1, relwidth=1)
    titulo = ctk.CTkLabel(frame_adonacion, text="Cambio de codigo donante", font=("Arial", 20, "bold"), text_color="#000000")
    titulo.place(relx=0.5, rely=0.07, anchor="center")

    frame_formulario_don = ctk.CTkFrame(frame_adonacion)
    frame_formulario_don.place(relx=0.5, rely=0.55, anchor="center")
    titulo_idDonante = ctk.CTkLabel(frame_formulario_don,text="IdDonante", text_color="#000000")
    titulo_idDonante.grid(row=0, column=0, padx=20, pady=5)
    idDonante= ctk.CTkEntry(frame_formulario_don, placeholder_text="Ingrese el Id del donante", width=250, height=40)
    idDonante.grid(row=1, column=0, padx=20, pady=5)

    titulo_codigo = ctk.CTkLabel(frame_formulario_don,text="Codigo nuevo", text_color="#000000")
    titulo_codigo.grid(row=0, column=1, padx=20, pady=5)
    codigo= ctk.CTkEntry(frame_formulario_don,placeholder_text="Ingrese el nuevo codigo del donante", width=250, height=40)
    codigo.grid(row=1, column=1,padx=20, pady=5)

    mensaje_error = ctk.CTkLabel(frame_formulario_don, text="", text_color="red")
    mensaje_error.grid(row=12, column= 0, columnspan=2, pady=5)

    def agregar_donacion():
        id_ingresado = idDonante.get()
        codigo_ingresado = codigo.get()

        #validaciones de datos
        mensaje_error.configure(text="") 
        if not id_ingresado:
            mensaje_error.configure(text="Debe ingresar un ID")
            return
        if not codigo_ingresado:
            mensaje_error.configure(text="Debe ingresar el nuevo codigo")
            return
        if not id_ingresado.isdigit():
            mensaje_error.configure(text="El ID debe ser un número")
            return
        try:
            cambio_codigo_donante(id_ingresado, codigo_ingresado, empleado_id,
                                          ruta=RUTA_BD)
        except (ValueError, PermissionError) as e:
            mensaje_error.configure(text=str(e))
            return
        except sqlite3.Error as e:
            print(e)
            mensaje_error.configure(text="No se pudo cambiar el codigo. Intentelo denuevo.")
            return

        mensaje_error.configure(
        text=f"Cambio hecho correctamente. ID: {id_ingresado}",text_color="green")
        def mostrar_confirmacion(id_ingresado, codigo_ingresado):
            frame_confirmacion = ctk.CTkFrame(pantalla)
            frame_confirmacion.place(relx=0, rely=0, relwidth=1, relheight=1)

            titulo = ctk.CTkLabel(frame_confirmacion,text="¡Cambio hecho correctamente!",font=("Arial", 26, "bold"))
            titulo.pack(pady=30)

            datos = ctk.CTkLabel(frame_confirmacion,text=f"ID del donante: {id_ingresado}\n"f"Codigo nuevo: {codigo}\n",font=("Arial", 18),justify="left")
            datos.pack(pady=20)
        mostrar_confirmacion(id_ingresado,codigo_ingresado)


    ingresar_donancion_boton = ctk.CTkButton(frame_formulario_don,text="Ingresar donacion",command= agregar_donacion, fg_color="red", hover_color="dimgray")
    ingresar_donancion_boton.grid(row = 13, column=0, columnspan=2, pady =20)