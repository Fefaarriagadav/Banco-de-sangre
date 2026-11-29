import customtkinter as ctk
import sqlite3
from pantallas.principal import mostrar_principal
from datos.configuracion import RUTA_BD
from datos.basededatos import inicializar_base
from pantallas.acceso_clinica import acceso_clinica
from pantallas.inhabilitacion_voluntaria import inhabilitar


def inhabilitar_validacion(pantalla, volver_login):
    inicializar_base()
    pantalla.title("Verificar Inhabilitar") #titulo que lleva arriba de todo
    ctk.set_default_color_theme("blue") # color de los botones
    # pantalla.state("zoomed") #atributos de la pantalla para que ocupe la pantalla completa
    pantalla.attributes('-zoomed', True) #atributo de la pantalla en linux / commentar para windows
    
    
    # iniciar sesión
    frame_login = ctk.CTkFrame(pantalla)
    frame_login.place(relx=0,rely=0,relheight=1, relwidth=1)

    mensaje = ctk.CTkLabel(frame_login, text="Validar donante", text_color="#000000", height = 80, width = 280, font=("Arial", 30)) #estructura del mensaje
    mensaje.place(relx=0.5, rely= 0.2,anchor = "center") #donde se vera el mensaje

    caja_id_donante = ctk.CTkEntry(frame_login, placeholder_text= "Ingrese su ID de donante", height = 80, width = 300, font =("Arial", 30))
    caja_codigo = ctk.CTkEntry(frame_login, placeholder_text= "Ingrese su Codigo", height = 80, width = 300, font =("Arial", 30))
    caja_id_donante.place(relx=0.5, rely=0.4, anchor="center") #donde se posiciona la caja de id en la pantalla
    caja_codigo.place(relx=0.5, rely=0.5, anchor="center") #donde se posiciona la caja de id en la pantalla
    caja_id_donante.bind("<Return>", lambda event: inciar_sesion_donante()) #cuando se apreta enter llama a la función de iniciar sesión

    espacio = ctk.CTkLabel(frame_login, text="", text_color="#000000", height = 80, width = 280, font=("Arial", 30))
    espacio.place(relx=0.5, rely= 0.3,anchor = "center") 
    
    def inciar_sesion_donante():
                    id_ingresado = caja_id_donante.get() #pide lo que se ingreso en la caja de id
                    codigo_ingresado = caja_codigo.get() #pido lo que se ingreso en la caja de codigo
                    conexion = sqlite3.connect(RUTA_BD) #conectamos a la base de datos para verificar que el id exista en personal
                    cursor = conexion.cursor() # hacer consultas a la base de datos
                    cursor.execute("SELECT * FROM DONANTES WHERE ID = ? AND CODIGO = ?", (id_ingresado, codigo_ingresado,))
                    resultado = cursor.fetchone() #devuelve el resultado de la busqueda en la base de datos
                    if resultado is not None:
                        cursor.execute("SELECT NOMBRE, ID FROM DONANTES WHERE ID = ?", (id_ingresado,)) #busca el nombre y el codigo y si son validos
                        resultado = cursor.fetchone()
                        nombre = resultado[0]
                        id = resultado[1] 
                        
                    conexion.close() #cerramos la conexión a la base de datos
                
                    if resultado is not None: # si encontro el id y se pasa a la pagina de inhabilitar
                        frame_login.place_forget()
                        inhabilitar(pantalla, id, nombre)
                        
                    else: #en caso que la base de datos no encuentre el id ingresado genera un mensaje de id invalido
                        mensaje.configure(text="ID o Codigo no valido. Intente nuevamente.")
                        caja_id_donante.delete(0, "end")
                        caja_codigo.delete(0, "end")
    
    #Boton para que se genere la busqueda, si se aprieta el boton llama a la función de inciar sesión
    boton = ctk.CTkButton(frame_login, text="Ingresar", command= inciar_sesion_donante,fg_color="gray",hover_color="dimgray", width=200, height=50) #boton para que el personal pueda ingresar a la aplicación
    boton.place(relx=0.5, rely=0.7, anchor="center") #donde se ve el boton de ingresar en la pantalla

    def cancelar_acceso():
            frame_login.destroy()
            volver_login()
    
    boton_volver = ctk.CTkButton(frame_login, text="Volver", command=cancelar_acceso, fg_color="red", hover_color="dimgray", width=100, height=25)
    boton_volver.place(relx=0.5, rely=0.8, anchor="center")


    pantalla.mainloop() #mantiene la aplicación abierta 
