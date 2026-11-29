import customtkinter as ctk #bibliteca de interfaz grafica
from pantallas.agregar_donante import mostrar_registro
from pantallas.evaluar_donante import mostrar_evaluacion
from pantallas.lista_donaciones import mostrar_lista_donaciones
from pantallas.pedir_donaciones import mostrar_pedir_donaciones
from pantallas.agregar_donacion import mostrar_adonacion
from pantallas.panel_vencimientos import mostrar_panel_vencimientos
from pantallas.stocks import mostrar_stocks
from pantallas.alertas_redistribucion import mostrar_alertas_redistribucion
from pantallas.solicitudes_pendientes import mostrar_solicitudes_pendientes
from servicios.despachos import consultar_solicitudes_pendientes
from pantallas.muestras import mostrar_muestras
from pantallas.cambiar_codigo import cambio_codigo
import sqlite3

def mostrar_principal(pantalla, nombre, rol, empleado_id, volver_login): #ventana principal una vez ya se haya ingresado sesión
    #se divide en frames para hacer mas facil el trabajo de cambio de pantallas y los clicks 
    frame_principal = ctk.CTkFrame(pantalla) #una nueva ventana en la pantalla
    frame_principal.place(relx=0,rely=0,relheight=1, relwidth=1) #donde se veera en la pantalla principal

    frame_contenido = ctk.CTkFrame(frame_principal, fg_color="transparent") #frame ocntenido, es generica ya que la puedo ocupar para un formulario de donantes como una nueva donación
    frame_contenido.place(relx=0 ,rely=0.08 ,relwidth= 1, relheight= 0.92)

    menu_lateral = ctk.CTkFrame(frame_principal, width=250, corner_radius=0, fg_color="#E0E0E0")
    #el menu lateral se crea aparte ya que puede estar en todos los frames
    def alternar_menu():
        if menu_lateral.winfo_manager() == "place": #winfo_maneger trae el resultado de si esta desplegado o no
            menu_lateral.place_forget() #si esta desplegado le dice que se cierre
            
        else: #en caso de estar cerrado, le indica en que parte de la pantalla tiene que posicionarse y con .lift lo despliega
            menu_lateral.place(x=0, y=75, relheight=0.85)
            menu_lateral.lift()

    #se crea el boton del menu, con todos sus atributos, cada vez que se apriete se trabaj la funcione de ver si esta desplegado o no
    boton_menu = ctk.CTkButton(frame_principal,text="☰", width=50, height=45, font=("Arial",28), fg_color="transparent", text_color="#333333", hover_color="#DDDDDD", command=alternar_menu)
    boton_menu.place(x=20, y=20) # donde se posiciona el boton de menu

    def cargar_inicio():
        for widget in frame_contenido.winfo_children():
            widget.destroy()
            
        tarjeta_bienvenida = ctk.CTkFrame(frame_contenido,width=600, height=250, corner_radius=20,fg_color= "#FFFFFF")
        tarjeta_bienvenida.place(relx=0.36, rely=0.25, anchor="center")
        
        titulo = ctk.CTkLabel(tarjeta_bienvenida, text="Banco de Sangre", font=("Arial", 30, "bold"), text_color="#000000")
        titulo_nombre = ctk.CTkLabel(tarjeta_bienvenida, text=f"¡Bienvenid@, {nombre}!", font=("Arial", 30, "bold"), text_color="#000000")
        titulo_rol = ctk.CTkLabel(tarjeta_bienvenida, text=f"Rol : {rol}", font=("Arial", 30, "bold"), text_color="#000000")
        
        titulo.place(relx=0.5,rely=0.2, anchor = "center")
        titulo_nombre.place(relx=0.5, rely=0.5, anchor ="center")
        titulo_rol.place(relx=0.5, rely=0.8, anchor="center")

        mostrar_panel_vencimientos(frame_contenido)

        #solicitudes pendientes
        tarjeta_solicitudes = ctk.CTkFrame(frame_contenido,width=580,height=225,fg_color="#FFFFFF",corner_radius=18,border_width=1,border_color="#E2E8F0")
        tarjeta_solicitudes.place(relx=0.36,rely=0.72,anchor="center")
        tarjeta_solicitudes.pack_propagate(False)
        ctk.CTkLabel(tarjeta_solicitudes,text="📋 Solicitudes de despacho pendientes",font=("Arial", 21, "bold"),text_color="#193653").pack(pady=(15, 8))
        label_emergencias = ctk.CTkLabel(tarjeta_solicitudes,text="Consultando emergencias...",font=("Arial", 18, "bold"),text_color="#C62828")
        label_emergencias.pack(pady=2)
        label_programadas = ctk.CTkLabel(tarjeta_solicitudes,text="",font=("Arial", 15),text_color="#64748B")
        label_programadas.pack(pady=2)

        #consulta las solicitudes desde la base de datos
        def actualizar_alertas_solicitudes():
            try:
                solicitudes = consultar_solicitudes_pendientes()
                emergencias = sum(1 for solicitud in solicitudes
                    if solicitud["TIPO"] == "Emergencia")
                programadas = sum(1 for solicitud in solicitudes
                    if solicitud["TIPO"] == "Programado")
                if emergencias > 0:
                    label_emergencias.configure(text=f"🚨 {emergencias} emergencias pendientes",text_color="#C62828")
                else:
                    label_emergencias.configure(text="No hay emergencias pendientes",text_color="#15803D")

                label_programadas.configure(text=f"📅 {programadas} despachos programados pendientes")

            except sqlite3.Error:
                label_emergencias.configure(text="No se pudieron consultar las solicitudes",text_color="#C62828")
                label_programadas.configure(text="")

        #botones en la ventana
        botones_alertas = ctk.CTkFrame(tarjeta_solicitudes,fg_color="transparent")
        botones_alertas.pack(pady=(14, 8))
        ctk.CTkButton(botones_alertas,text="Revisar solicitudes",command=abrir_solicitudes,width=210,height=38,fg_color="#193653",hover_color="#284B6D",font=("Arial", 14, "bold")).pack(side="left", padx=8)
        ctk.CTkButton(botones_alertas,text="⟳ Actualizar",command=actualizar_alertas_solicitudes,width=140,height=38,fg_color="#64748B",hover_color="#475569",font=("Arial", 14)).pack(side="left", padx=8)

        #cargar al inicio
        actualizar_alertas_solicitudes()
        menu_lateral.place_forget()
    
    # Botón Inicio
    boton_inicio = ctk.CTkButton(menu_lateral, text="🏠 Inicio", width=210, height=45, text_color="#000000", fg_color="#FCD34D", hover_color="#FBBF24", command=cargar_inicio)
    boton_inicio.place(x=20, y=40)
    boton_donante = ctk.CTkButton(menu_lateral, text="Agregar nuevo donante 🧬", width=210, height=45, text_color="#000000", fg_color="#C0F1FF", command=lambda: mostrar_registro(frame_contenido,rol))
    boton_donante.place(x=20, y=100)
    ctk.CTkButton(menu_lateral, text="Actualizar habilitación 🩺", width=210, height=45, command=lambda: mostrar_evaluacion(frame_contenido, empleado_id, rol)).place(x=20, y=160)

    boton_pedir_donaciones = ctk.CTkButton(menu_lateral, text="Pedir donaciones 📤", width=210, height=45, text_color="#000000", fg_color="#7BDA92", command=lambda: mostrar_pedir_donaciones(frame_contenido))
    boton_pedir_donaciones.place(x=20, y=220)

    
    boton_donancion = ctk.CTkButton(menu_lateral, text="Agregar nueva donación 🩸", width=210, height=45, text_color="#000000", fg_color="#B4EBC8", command=lambda: mostrar_adonacion(frame_contenido,rol,empleado_id))
    boton_donancion.place(x=20, y=280)

    def abrir_alertas():
        mostrar_alertas_redistribucion(frame_contenido)
        menu_lateral.place_forget()

    boton_alertas_stock = ctk.CTkButton(menu_lateral, text="Alertas Sobreabastecimiento 📈", width=210, height=45, text_color="#000000", fg_color="#EB9567", command=abrir_alertas)
    boton_alertas_stock.place(x=20, y=400)

    boton_lista_donaciones = ctk.CTkButton(menu_lateral, text="Lista de donaciones 🧾", width=210, height=45, text_color="#000000", fg_color="#F0F084", command=lambda: mostrar_lista_donaciones(frame_contenido))
    boton_lista_donaciones.place(x=20, y=340)

    def abrir_stocks():
        mostrar_stocks(frame_contenido)
        menu_lateral.place_forget()

    def abrir_solicitudes():
        mostrar_solicitudes_pendientes(frame_contenido,rol,empleado_id,lambda: mostrar_pedir_donaciones(frame_contenido))
        menu_lateral.place_forget()

    boton_stocks = ctk.CTkButton(menu_lateral, text="Stocks 📦", width=210, height=45, text_color="#FFFFFF", fg_color="#6EAAE6", command=abrir_stocks)
    boton_stocks.place(x=20, y=460)

    def cerrar_sesion():
        frame_principal.destroy()
        volver_login()

    boton_solicitudes = ctk.CTkButton(menu_lateral,text="Solicitudes de despacho 📋",command=abrir_solicitudes,width=210,height=45,fg_color="#193653",text_color="#FFFFFF")
    boton_solicitudes.place(x=20, y=520)
    def abrir_muestras():
        mostrar_muestras(frame_contenido, empleado_id)
        menu_lateral.place_forget()

    if str(rol).strip().casefold() == "enfermero":
        boton_muestras = ctk.CTkButton(
            menu_lateral,
            text="Muestras de laboratorio",
            command=abrir_muestras,
            width=210,
            height=45,
            fg_color="#7C3AED",
            hover_color="#6D28D9",
            text_color="#FFFFFF",
        )
        boton_muestras.place(x=20, y=580)


    boton_codigo = ctk.CTkButton(menu_lateral, text="Cambiar Codigo Donante 🔐", width=210, height=45, text_color="#FFFFFF", fg_color="#2D0F5B", command=lambda: cambio_codigo(frame_contenido,rol,empleado_id))
    boton_codigo.place(x=20, y=640)
    
    boton_cerrar_sesion = ctk.CTkButton(menu_lateral, text="Cerrar sesión", width=210, height=45, text_color="#FFFFFF", fg_color="#FF0000", command=cerrar_sesion)
    boton_cerrar_sesion.place(x=20, y=700)

    cargar_inicio()
    
    boton_menu.lift()