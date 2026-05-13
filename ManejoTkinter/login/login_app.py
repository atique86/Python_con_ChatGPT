import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo, showerror

ventana = tk.Tk()
ventana.geometry('600x400')
ventana.title('Login App')
ventana.configure(bg='blue')

# Grid de la ventana
ventana.columnconfigure(0, weight=1)
ventana.rowconfigure(0, weight=1)

# Crear estilos
estilo = ttk.Style()
estilo.theme_use('clam')
estilo.configure('TFrame', background='blue')
estilo.configure('TLabel', background='blue', foreground='white')
estilo.configure('TButton', background='#005f73')
estilo.map('TButton', background=[('active', '#0a9396')])

# Frame
frame = ttk.Frame(ventana)
frame.columnconfigure(0, weight=1)
frame.columnconfigure(1, weight=3)

# Título
etiqueta = ttk.Label(frame, text='Login', font=('Arial', 20))
etiqueta.grid(row=0, column=0, columnspan=2)

# Usuario
usuario_etiqueta = ttk.Label(frame, text='Usuario:')
usuario_etiqueta.grid(row=1, column=0, sticky=tk.W, pady=5, padx=5)

usuario_caja = ttk.Entry(frame)
usuario_caja.grid(row=1, column=1, sticky=tk.E, pady=5, padx=5)

# Contraseña
contraseña_etiqueta = ttk.Label(frame, text='Contraseña:')
contraseña_etiqueta.grid(row=2, column=0, sticky=tk.W, pady=5, padx=5)

contraseña_caja = ttk.Entry(frame, show='*')
contraseña_caja.grid(row=2, column=1, sticky=tk.E, pady=5, padx=5)

frame.grid(row=0, column=0)

# Botón
boton_login = ttk.Button(frame, text='Enviar')
boton_login.grid(row=3, column=0, columnspan=2, pady=10)

# Función validar
def validar(event):
    usuario = usuario_caja.get()
    contraseña = contraseña_caja.get()
    if usuario == 'admin' and contraseña == '1234':
        showinfo('Login exitoso', 'Bienvenido al sistema')
    else:
        showerror('Login fallido', 'Usuario o contraseña incorrectos')

# Asociar eventos al botón de login 
boton_login.bind('<Return>', validar) # Al presionar la tecla Enter 
boton_login.bind('<Button-1>', validar) # Al hacer clic con el mouse (Button-1 es el botón izquierdo del mouse)

ventana.mainloop()
