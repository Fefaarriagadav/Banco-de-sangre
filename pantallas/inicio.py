import customtkinter as ctk
import sqlite3
from servicios.vencimientos import iniciar_actualizacion
from pantallas.principal import mostrar_principal
from datos.configuracion import RUTA_BD
from datos.basededatos import inicializar_base
from pantallas.acceso_clinica import acceso_clinica
from pantallas.inhabilitacion_validar import inhabilitar_validacion


def iniciar_app():
    inicializar_base()
    #se crea la primera ventana, donde se debe inciiar sesión
    pantalla = ctk.CTk()
    iniciar_actualizacion(pantalla)
    pantalla.title("Banco de sangre") #titulo que lleva arriba de todo
    ctk.set_default_color_theme("blue") # color de los botones
    # pantalla.state("zoomed") #atributos de la pantalla para que ocupe la pantalla completa
    pantalla.attributes('-zoomed', True) #atributo de la pantalla en linux / commentar para windows
    
    # iniciar sesión
    frame_login = ctk.CTkFrame(pantalla)
    frame_login.place(relx=0,rely=0,relheight=1, relwidth=1)
    #caja de texto donde se debe ingresar el id
    caja_id = ctk.CTkEntry(frame_login, placeholder_text= "Ingrese su ID", height = 80, width = 300, font =("Arial", 30))
    caja_id.place(relx=0.5, rely=0.4, anchor="center") #donde se posiciona la caja de id en la pantalla
    caja_id.bind("<Return>", lambda event: inciar_sesion()) #cuando se apreta enter llama a la función de iniciar sesión


    def volver_login():
        caja_id.delete(0, "end")
        mensaje.configure(text="")
        frame_login.place(relx=0, rely=0, relwidth=1, relheight=1)
        frame_login.lift()
        caja_id.focus_set()

    mensaje = ctk.CTkLabel(frame_login, text="", text_color="#000000", height = 80, width = 280, font=("Arial", 30)) #estructura del mensaje
    mensaje.place(relx=0.5, rely= 0.3,anchor = "center") #donde se veera el mensaje
    
    def inciar_sesion():
        id_ingresado = caja_id.get() #pide lo que se ingreso en la caja de id
        conexion = sqlite3.connect(RUTA_BD) #conectamos a la base de datos para verificar que el id exista en personal
        cursor = conexion.cursor() # hacer consultas a la base de datos
        cursor.execute("SELECT * FROM PERSONAL WHERE ID_EMPLEADO = ?", (id_ingresado,)) #consulta por una tupla por eso una , dsp de id_ingresado
        resultado = cursor.fetchone() #devuelve el resultado de la busqueda en la base de datos
        if resultado is not None:
            cursor.execute("SELECT NOMBRE, ROL  FROM PERSONAL WHERE ID_EMPLEADO = ?", (id_ingresado,)) #busca el nombre y rol asociado al id que fue ingresado
            resultado = cursor.fetchone()
            nombre = resultado[0] #entrega una lista en el orden escrito por lo tanto nombre sera lo primero dsp el rol
            rol = resultado[1]
        conexion.close() #cerramos la conexión a la base de datos
    
        if resultado is not None: # si encontro el id, cierra la pagina de iniciar seisón y pasa a la pantalla principal
            frame_login.place_forget()
            mostrar_principal(pantalla, nombre, rol, id_ingresado, volver_login)
            mensaje.configure(text="Bienvenido, Personal Autorizado")
            
        else: #en caso que la base de datos no encuentre el id ingresado genera un mensaje de id invalido
            mensaje.configure(text="ID no encontrado. Intente nuevamente.")
            caja_id.delete(0, "end")
    
    #Boton para que se genere la busqueda, si se aprieta el boton llama a la función de inciar sesión
    boton = ctk.CTkButton(frame_login, text="Ingresar", command= inciar_sesion,fg_color="gray",hover_color="dimgray", width=200, height=50) #boton para que el personal pueda ingresar a la aplicación
    boton.place(relx=0.5, rely=0.5, anchor="center") #donde se ve el boton de ingresar en la pantalla

    boton_hospital = ctk.CTkButton(frame_login, text="Hospital/Clinica 🏥", command=lambda: acceso_clinica(pantalla, volver_login), fg_color="red", hover_color="dimgray", width=200, height=50) #boton para que el hospital pueda ingresar a la aplicación
    boton_hospital.place(relx=0.5, rely=0.6, anchor="center")

    boton_inhabilitar = ctk.CTkButton(frame_login, text="Inhabilitacion voluntaria ❌", command=lambda: inhabilitar_validacion(pantalla, volver_login),text_color="#FFFFFF", fg_color="#2D0F5B", width=200, height=50) #boton para que los donantes de inhabiliten voluntariamente
    boton_inhabilitar.place(relx=0.5, rely=0.7, anchor="center")

    pantalla.mainloop() #mantiene la aplicación abierta 
