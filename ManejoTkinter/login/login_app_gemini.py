import tkinter as tk
from tkinter import messagebox

def validar_login():
    usuario = entry_usuario.get()
    password = entry_password.get()
    
    # Lógica de validación
    if usuario == "admin" and password == "1234":
        messagebox.showinfo("Éxito", "Valores correctos. ¡Bienvenido!")
    else:
        messagebox.showerror("Error", "Valores incorrectos. Intente de nuevo.")

# Configuración de la ventana principal
root = tk.Tk()
root.title("Login App")
root.geometry("300x250")
root.configure(bg="#1e1e1e")  # Fondo oscuro para la ventana principal

# Estilos comunes para el tema oscuro
bg_color = "#2d2d2d"  # Gris oscuro para el Frame
fg_color = "#ffffff"  # Blanco para el texto
entry_bg = "#3c3c3c"  # Gris ligeramente más claro para campos de texto
btn_color = "#0078d4"  # Azul para resaltar el botón

# Creación del Frame principal
frame_login = tk.Frame(root, bg=bg_color, padx=20, pady=20, highlightbackground="#444", highlightthickness=1)
frame_login.place(relx=0.5, rely=0.5, anchor="center") # Centrar el frame en la ventana

# Titulo
lbl_titulo = tk.Label(frame_login, text="LOGIN", font=("Arial", 16, "bold"), bg=bg_color, fg=fg_color)
lbl_titulo.grid(row=0, column=0, columnspan=2, pady=(0, 20))

# Etiqueta y entrada de Usuario
lbl_usuario = tk.Label(frame_login, text="Usuario:", bg=bg_color, fg=fg_color)
lbl_usuario.grid(row=1, column=0, sticky="w", pady=5)

entry_usuario = tk.Entry(frame_login, bg=entry_bg, fg=fg_color, insertbackground="white", borderwidth=0)
entry_usuario.grid(row=1, column=1, pady=5, padx=5)

# Etiqueta y entrada de Password
lbl_password = tk.Label(frame_login, text="Password:", bg=bg_color, fg=fg_color)
lbl_password.grid(row=2, column=0, sticky="w", pady=5)

entry_password = tk.Entry(frame_login, bg=entry_bg, fg=fg_color, show="*", insertbackground="white", borderwidth=0)
entry_password.grid(row=2, column=1, pady=5, padx=5)

# Botón de Enviar
btn_enviar = tk.Button(frame_login, text="Enviar", command=validar_login, 
                       bg=btn_color, fg=fg_color, activebackground="#005a9e", 
                       activeforeground="white", width=15, relief="flat")
btn_enviar.grid(row=3, column=0, columnspan=2, pady=(20, 0))

root.mainloop()