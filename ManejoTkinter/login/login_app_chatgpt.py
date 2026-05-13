import tkinter as tk
from tkinter import messagebox

# Función para validar login
def validar_login():
    usuario = entry_usuario.get()
    password = entry_password.get()
    
    if usuario == "admin" and password == "1234":
        messagebox.showinfo("Resultado", "Valores correctos")
    else:
        messagebox.showerror("Resultado", "Valores incorrectos")

# Ventana principal
ventana = tk.Tk()
ventana.title("Login")
ventana.geometry("350x200")
ventana.resizable(False, False)

# ======== Tema oscuro ========
color_fondo = "#1e1e1e"
color_frame = "#2c2c2c"
color_texto = "#ffffff"
color_entry = "#3c3f41"
color_boton = "#4a90e2"

ventana.configure(bg=color_fondo)

# Frame principal
frame_login = tk.Frame(ventana, bg=color_frame, padx=20, pady=20)
frame_login.grid(row=0, column=0, padx=20, pady=20)

# Etiqueta Usuario
label_usuario = tk.Label(frame_login, 
                         text="Usuario:", 
                         bg=color_frame, 
                         fg=color_texto)
label_usuario.grid(row=0, column=0, sticky="w", pady=5)

# Campo Usuario
entry_usuario = tk.Entry(frame_login, 
                        bg=color_entry, 
                        fg=color_texto, 
                        insertbackground=color_texto)
entry_usuario.grid(row=0, column=1, pady=5)

# Etiqueta Password
label_password = tk.Label(frame_login, 
                          text="Password:", 
                          bg=color_frame, 
                          fg=color_texto)
label_password.grid(row=1, column=0, sticky="w", pady=5)

# Campo Password
entry_password = tk.Entry(frame_login, 
                         show="*", 
                         bg=color_entry, 
                         fg=color_texto, 
                         insertbackground=color_texto)
entry_password.grid(row=1, column=1, pady=5)

# Botón Enviar
boton_enviar = tk.Button(frame_login, 
                         text="Enviar", 
                         command=validar_login,
                         bg=color_boton,
                         fg="white",
                         activebackground="#357ABD",
                         activeforeground="white",
                         relief="flat")
boton_enviar.grid(row=2, column=0, columnspan=2, pady=15, sticky="ew")

# Ejecutar aplicación
ventana.mainloop()
