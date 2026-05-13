import tkinter as tk
from tkinter import ttk

# Crear la ventana principal
ventana = tk.Tk()
# Redimesionar la ventana
ventana.geometry("900x600")
# Modificar el título de la ventana
ventana.title("Mi primera ventana")
# Color de fondo de la ventana
ventana.config(bg="lightblue")

def saludar(nombre):
    print(f'Hola {nombre}, soy un botón')

# Crear un botón
# boton_1 = ttk.Button(ventana, text='Enviar', command=saludar) # Llamado a la función sin argumentos, se ejecutará al hacer clic en el botón
boton_1 = ttk.Button(ventana, text='Enviar', command=lambda:saludar('Juan')) # Usamos lambda para pasar un argumento a la función saludar
# Publicar el botón en la ventana
boton_1.pack(pady=20)

# Mostrar la ventana
ventana.mainloop()
