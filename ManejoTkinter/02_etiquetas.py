import tkinter as tk
from tkinter import ttk

# Crear la ventana principal
ventana = tk.Tk()

# Redimesionar la ventana
ventana.geometry("900x600")

# Modificar el título de la ventana
ventana.title("Mi primera ventana")

# Evitar que la ventana se redimensione
ventana.resizable(0, 0)

# Color de fondo de la ventana
ventana.config(bg="lightblue")
#ventana.configure(background='#1d2d44')
# Paleta de colores en https://htmlcolorcodes.com/

# Crear una etiqueta
etiqueta = ttk.Label(ventana, text='Hola, soy una etiqueta')

# Cambiar el texto usando el metodo configure
etiqueta.configure(text='Hola, soy una etiqueta modificada')

# Cambiar el texto con ayuda de la llave text
etiqueta['text'] = 'Adiós'

# Publicar la etiqueta en la ventana
etiqueta.pack(pady=20)

# Mostrar la ventana
ventana.mainloop()
