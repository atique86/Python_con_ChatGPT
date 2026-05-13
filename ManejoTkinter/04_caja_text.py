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

def mostrar():
    texto = caja_text.get() # Obtener el texto ingresado en la caja de texto
    etiqueta['text'] = texto # Actualizar el texto de la etiqueta con el valor ingresado en la caja de texto

# Caja de texto
caja_text = ttk.Entry(ventana, font=('Comic Sans MS', 14))
# Publicar la caja de texto en la ventana
caja_text.pack(pady=20)

# Crear botón enviar
boton = ttk.Button(ventana, text='Enviar', command=mostrar)
# Publicar el botón en la ventana
boton.pack(pady=20)

# Crear etiqueta para mostrar el texto ingresado
etiqueta = ttk.Label(ventana, text='Valor Inicial', font=('Comic Sans MS', 14))
# Publicar la etiqueta en la ventana
etiqueta.pack(pady=20)

# Mostrar la ventana
ventana.mainloop()
