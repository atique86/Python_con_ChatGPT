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

# Manejo de grid (rejilla o cuadricula)
boton_1 = ttk.Button(ventana, text='Botón 1')
boton_2 = ttk.Button(ventana, text='Botón 2')
boton_3 = ttk.Button(ventana, text='Botón 3')

# Configurar el grid
ventana.columnconfigure(0, weight=1)
ventana.columnconfigure(1, weight=1)
ventana.columnconfigure(2, weight=1)

ventana.rowconfigure(0, weight=1)
ventana.rowconfigure(1, weight=1)
ventana.rowconfigure(2, weight=1)

# Publicar los botones en la ventana usando grid de manera horizontal
boton_1.grid(row=0, column=0, sticky=tk.SE, ipadx=20, ipady=20) # Fila 0, columna 0
boton_2.grid(row=0, column=1, sticky=tk.NSEW, padx=20, pady=20) # Fila 0, columna 1
boton_3.grid(row=0, column=2, sticky='nw') # Fila 0, columna 2

'''# Publicar los botones en la ventana usando grid de manera vertical
boton_1.grid(row=0, column=0) # Fila 0, columna 0
boton_2.grid(row=1, column=0) # Fila 0, columna 1
boton_3.grid(row=2, column=0) # Fila 0, columna 2 '''

'''# Publicar los botones en la ventana usando grid de manera diagonal
boton_1.grid(row=0, column=0) # Fila 0, columna 0
boton_2.grid(row=1, column=1) # Fila 0, columna 1
boton_3.grid(row=2, column=2) # Fila 0, columna 2 '''

# Mostrar la ventana
ventana.mainloop()
