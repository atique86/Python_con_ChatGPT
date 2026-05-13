import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showinfo

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        # Configuración de la ventana principal
        self.configurar_ventana()
        self.configurar_grid()
        self.mostrar_tabla()
        
        
    def configurar_ventana(self):
        self.title('Manejo de ventanas con POO')
        self.geometry('600x400')
        self.configure(bg='#1e1e1e')  # Fondo oscuro
        
    def configurar_grid(self):
        # Configurar el grid de la ventana para centrar el frame
        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=0)
        
    def mostrar_tabla(self):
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
        self.tabla = ttk.Treeview(self, columns=columnas, show='headings')

        # Encabezados de la tabla
        self.tabla.heading('Id', text='Id', anchor=tk.CENTER) # Centrar el texto del encabezado
        self.tabla.heading('Nombre', text='Nombre', anchor='w') # Alinear a la izquierda el texto del encabezado
        self.tabla.heading('Edad', text='Edad', anchor='e') # Alinear a la derecha el texto del encabezado
        
        # Formato a las columnas
        self.tabla.column('Id', width=80)
        self.tabla.column('Nombre', width=120)
        self.tabla.column('Edad', width=120)
        
        # Cargar datos a la tabla
        datos = [
            (1, 'Juan', 25),
            (2, 'María', 30),
            (3, 'Pedro', 22),
            (4, 'Ana', 28)
        ]   
        for dato in datos:
            self.tabla.insert(parent='', index=tk.END, values=dato)
            
        # Agregar barra de desplazamiento vertical
        scrollbar = ttk.Scrollbar(self, orient=tk.VERTICAL, command=self.tabla.yview)
        self.tabla.configure(yscroll=scrollbar.set)
        scrollbar.grid(row=0, column=1, sticky='ns', pady=20) # Publicar la barra de desplazamiento
        
    # Mostrar registro seleccionado
    def mostrar_registro_seleccionado(self,event):
        print('Ejecutando metodo registro seleccionado')
        elemento_seleccionado = self.tabla.selection()[0] # Solo se procesa el primer registro seleccionado
        elemento = self.tabla.item(elemento_seleccionado)
        persona = elemento['values'] # Tupla de persona
        print(persona)
        showinfo(title='Persona seleccionada', message=f'Persona: {persona}')
        
if __name__ == '__main__':
    app = App()
    app.mainloop()
        
        