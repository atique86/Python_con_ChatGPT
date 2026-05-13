import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo

# Creamos un componente de tipo ventana
ventana = tk.Tk()
ventana.geometry('600x400')
ventana.configure(bg='#1e1e1e')  # Fondo oscuro
ventana.title('Tablas en Tkinter')

# Configurar el grid de la ventana para centrar la tabla
ventana.columnconfigure(0, weight=1)
ventana.columnconfigure(1, weight=0)

# Definir estilos para la tabla
estilo = ttk.Style()
estilo.theme_use('clam') # Manejo del tema oscuro
estilo.configure('Treeview',
                 background='#2d2d2d',
                 foreground='white',
                 fieldbackground='#2d2d2d',
                 rowheight=30) # Estilo para las filas de la tabla
estilo.map('Treeview',
           background=[('selected', '#0e639c')],
              foreground=[('selected', 'white')]) # Estilo para filas seleccionadas


# Definir las columnas de la tabla
columnas = ('Id', 'Nombre', 'Edad')
tabla = ttk.Treeview(ventana, columns=columnas, show='headings')

# Encabezados de la tabla
tabla.heading('Id', text='Id', anchor=tk.CENTER) # Centrar el texto del encabezado
tabla.heading('Nombre', text='Nombre', anchor='w') # Alinear a la izquierda el texto del encabezado
tabla.heading('Edad', text='Edad', anchor='e') # Alinear a la derecha el texto del encabezado

# Formato a las columnas
tabla.column('Id', width=80)
tabla.column('Nombre', width=120)
tabla.column('Edad', width=120)

# Cargar datos a la tabla
datos = [
    (1, 'Juan', 25),
    (2, 'María', 30),
    (3, 'Pedro', 22),
    (4, 'Ana', 28)
]   
for dato in datos:
    tabla.insert(parent='', index=tk.END, values=dato)
    
# Agregar barra de desplazamiento vertical
scrollbar = ttk.Scrollbar(ventana, orient=tk.VERTICAL, command=tabla.yview)
tabla.configure(yscroll=scrollbar.set)
scrollbar.grid(row=0, column=1, sticky='ns', pady=20) # Publicar la barra de desplazamiento

# Mostrar registro seleccionado
def mostrar_registro_seleccionado(event):
    print('Ejecutando metodo registro seleccionado')
    elemento_seleccionado = tabla.selection()[0] # Solo se procesa el primer registro seleccionado
    elemento = tabla.item(elemento_seleccionado)
    persona = elemento['values'] # Tupla de persona
    print(persona)
    showinfo(title='Persona seleccionada', message=f'Persona: {persona}')

# Asociar el evento select de la tabla
tabla.bind('<<TreeviewSelect>>', mostrar_registro_seleccionado)

# Publicar la tabla
tabla.grid(row=0, column=0, sticky='nsew', padx=20, pady=20)

# Publicar la ventana
ventana.mainloop()