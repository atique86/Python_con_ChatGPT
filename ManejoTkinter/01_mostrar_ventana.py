import tkinter as tk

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

# Mostrar la ventana
ventana.mainloop()
