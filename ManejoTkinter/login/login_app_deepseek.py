import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo, showerror

# Configuración de la ventana principal
ventana = tk.Tk()
ventana.title('Login')
ventana.geometry('600x400')
ventana.configure(bg='#1e1e1e')  # Fondo oscuro

# Configurar el grid de la ventana para centrar el frame
ventana.columnconfigure(0, weight=1)
ventana.rowconfigure(0, weight=1)

# ----- ESTILOS OSCUROS -----
estilo = ttk.Style()
estilo.theme_use('clam')

# Colores del tema oscuro
fondo_ventana = '#1e1e1e'
fondo_frame = '#2d2d2d'
texto_color = '#ffffff'
entrada_fondo = '#3c3c3c'
entrada_texto = '#ffffff'
boton_fondo = '#0e639c'
boton_texto = '#ffffff'
boton_active = '#1177bb'

# Configuración de estilos
estilo.configure('TFrame', background=fondo_frame)
estilo.configure('TLabel', background=fondo_frame, foreground=texto_color, font=('Arial', 11))
estilo.configure('TEntry', 
                 fieldbackground=entrada_fondo, 
                 foreground=entrada_texto,
                 insertcolor=texto_color)  # Color del cursor
estilo.configure('TButton', 
                 background=boton_fondo, 
                 foreground=boton_texto,
                 font=('Arial', 11, 'bold'),
                 borderwidth=1,
                 focuscolor='none')
estilo.map('TButton',
           background=[('active', boton_active), ('pressed', '#0a4b6e')],
           foreground=[('active', '#ffffff')])

# ----- FRAME PRINCIPAL (con grid) -----
frame = ttk.Frame(ventana, padding=20)
frame.grid(row=0, column=0)

# Configurar columnas del frame para que se expandan adecuadamente
frame.columnconfigure(0, weight=1)
frame.columnconfigure(1, weight=3)

# ----- TÍTULO "Login" -----
titulo = ttk.Label(frame, text='Login', font=('Arial', 20, 'bold'))
titulo.grid(row=0, column=0, columnspan=2, pady=(0, 20))

# ----- USUARIO -----
etiqueta_usuario = ttk.Label(frame, text='Usuario:')
etiqueta_usuario.grid(row=1, column=0, sticky='w', pady=5, padx=5)

entrada_usuario = ttk.Entry(frame, width=30)
entrada_usuario.grid(row=1, column=1, sticky='ew', pady=5, padx=5)

# ----- CONTRASEÑA -----
etiqueta_password = ttk.Label(frame, text='Contraseña:')
etiqueta_password.grid(row=2, column=0, sticky='w', pady=5, padx=5)

entrada_password = ttk.Entry(frame, show='*', width=30)
entrada_password.grid(row=2, column=1, sticky='ew', pady=5, padx=5)

# ----- BOTÓN DE ENVÍO -----
boton_login = ttk.Button(frame, text='Enviar')
boton_login.grid(row=3, column=0, columnspan=2, pady=20)

# ----- FUNCIÓN DE VALIDACIÓN -----
def validar(event=None):
    usuario = entrada_usuario.get()
    password = entrada_password.get()
    
    if usuario == 'admin' and password == '1234':
        showinfo('✅ Acceso concedido', '¡Bienvenido al sistema!')
    else:
        showerror('❌ Acceso denegado', 'Usuario o contraseña incorrectos')

# Asociar evento al botón (clic y tecla Enter)
boton_login.bind('<Button-1>', validar)   # Clic del mouse
#boton_login.bind('<Return>', validar)     # Tecla Enter
ventana.bind('<Return>', lambda e: validar())  # Enter desde cualquier lugar

# Dar foco al campo de usuario para empezar a escribir
entrada_usuario.focus()

# Centrar la ventana en la pantalla
ventana.update_idletasks()
ancho = ventana.winfo_width()
alto = ventana.winfo_height()
x = (ventana.winfo_screenwidth() // 2) - (ancho // 2)
y = (ventana.winfo_screenheight() // 2) - (alto // 2)
ventana.geometry(f'{ancho}x{alto}+{x}+{y}')

# Iniciar la aplicación
ventana.mainloop()
