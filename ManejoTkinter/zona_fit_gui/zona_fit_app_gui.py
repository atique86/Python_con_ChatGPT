import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showerror, showinfo, askyesno

from cliente import Cliente
from cliente_dao import ClienteDAO


class App(tk.Tk):

    COLOR_VENTANA = "#1d2d44"

    def __init__(self):
        super().__init__()
        self.id_cliente = None
        self.configurar_ventana()
        self.configurar_grid()
        self.mostrar_titulo()
        self.mostrar_formulario()
        self.crear_tabla()
        self.mostrar_botones()
        self.recargar_datos()

    # -----------------------------
    # CONFIGURACIÓN INICIAL
    # -----------------------------

    def configurar_ventana(self):
        self.geometry("800x550")
        self.title("Zona Fit App")
        self.configure(background=self.COLOR_VENTANA)

        self.estilos = ttk.Style()
        self.estilos.theme_use("clam")

        self.estilos.configure(
            "TLabel", background=self.COLOR_VENTANA, foreground="white"
        )

        self.estilos.configure("TFrame", background=self.COLOR_VENTANA)

        self.estilos.configure(
            "Treeview",
            background="black",
            foreground="white",
            fieldbackground="black",
            rowheight=22,
        )

        self.estilos.configure(
            "Treeview.Heading", background="#2d2d2d", foreground="white"
        )

        self.estilos.configure("TButton", background="#005f73", foreground="white")

        self.estilos.map("TButton", background=[("active", "#0a9396")])

    def configurar_grid(self):
        self.columnconfigure(0, weight=1)
        self.columnconfigure(1, weight=1)

        self.rowconfigure(0, weight=0)
        self.rowconfigure(1, weight=1)
        self.rowconfigure(2, weight=0)

    # -----------------------------
    # UI
    # -----------------------------

    def mostrar_titulo(self):
        etiqueta = ttk.Label(self, text="Zona Fit (GYM)", font=("Arial", 20))
        etiqueta.grid(row=0, column=0, columnspan=2, pady=20)

    def mostrar_formulario(self):
        self.frame_form = ttk.Frame(self)
        self.frame_form.grid(row=1, column=0, padx=20, pady=20, sticky="n")

        ttk.Label(self.frame_form, text="Nombre:").grid(
            row=0, column=0, pady=10, sticky=tk.W
        )
        self.nombre_t = ttk.Entry(self.frame_form)
        self.nombre_t.grid(row=0, column=1)

        ttk.Label(self.frame_form, text="Apellido:").grid(
            row=1, column=0, pady=10, sticky=tk.W
        )
        self.apellido_t = ttk.Entry(self.frame_form)
        self.apellido_t.grid(row=1, column=1)

        ttk.Label(self.frame_form, text="Membresía:").grid(
            row=2, column=0, pady=10, sticky=tk.W
        )
        self.membresia_t = ttk.Entry(self.frame_form)
        self.membresia_t.grid(row=2, column=1)

    def crear_tabla(self):
        self.frame_tabla = ttk.Frame(self)
        self.frame_tabla.grid(row=1, column=1, padx=20, pady=20, sticky="nsew")

        columnas = ("Id", "Nombre", "Apellido", "Membresia")

        self.tabla = ttk.Treeview(
            self.frame_tabla, columns=columnas, show="headings", height=12
        )

        for col in columnas:
            self.tabla.heading(col, text=col)
            self.tabla.column(col, anchor=tk.CENTER if col == "Id" else tk.W, width=100)

        scrollbar = ttk.Scrollbar(
            self.frame_tabla, orient=tk.VERTICAL, command=self.tabla.yview
        )

        self.tabla.configure(yscroll=scrollbar.set)

        self.tabla.grid(row=0, column=0, sticky="nsew")
        scrollbar.grid(row=0, column=1, sticky="ns")

        self.tabla.bind("<<TreeviewSelect>>", self.cargar_cliente)

    def mostrar_botones(self):
        self.frame_botones = ttk.Frame(self)
        self.frame_botones.grid(row=2, column=0, columnspan=2, pady=20)

        ttk.Button(
            self.frame_botones, text="Guardar", command=self.validar_cliente
        ).grid(row=0, column=0, padx=20)

        ttk.Button(
            self.frame_botones, text="Eliminar", command=self.eliminar_cliente
        ).grid(row=0, column=1, padx=20)

        ttk.Button(self.frame_botones, text="Limpiar", command=self.limpiar_datos).grid(
            row=0, column=2, padx=20
        )

    # -----------------------------
    # LÓGICA
    # -----------------------------

    def validar_cliente(self):
        nombre = self.nombre_t.get().strip()
        apellido = self.apellido_t.get().strip()
        membresia = self.membresia_t.get().strip()

        if not (nombre and apellido and membresia):
            showerror("Atención", "Debe llenar el formulario completo")
            return

        try:
            membresia = int(membresia)
        except ValueError:
            showerror("Atención", "La membresía debe ser numérica")
            self.membresia_t.focus_set()
            return

        self.guardar_cliente(nombre, apellido, membresia)

    def guardar_cliente(self, nombre, apellido, membresia):
        if self.id_cliente is None:
            cliente = Cliente(nombre=nombre, apellido=apellido, membresia=membresia)
            ClienteDAO.insertar(cliente)
            showinfo("Agregar", "Cliente agregado correctamente")
        else:
            cliente = Cliente(self.id_cliente, nombre, apellido, membresia)
            ClienteDAO.actualizar(cliente)
            showinfo("Actualizar", "Cliente actualizado correctamente")

        self.recargar_datos()

    def cargar_cliente(self, event):
        seleccion = self.tabla.selection()
        if not seleccion:
            return

        item = self.tabla.item(seleccion[0])
        valores = item["values"]

        self.id_cliente = valores[0]

        self.limpiar_formulario()

        self.nombre_t.insert(0, valores[1])
        self.apellido_t.insert(0, valores[2])
        self.membresia_t.insert(0, valores[3])

    def eliminar_cliente(self):
        if self.id_cliente is None:
            showerror("Atención", "Seleccione un cliente")
            return

        if askyesno("Confirmar", "¿Desea eliminar este cliente?"):
            cliente = Cliente(id=self.id_cliente)
            ClienteDAO.eliminar(cliente)
            showinfo("Eliminado", "Cliente eliminado correctamente")
            self.recargar_datos()

    def recargar_datos(self):
        for item in self.tabla.get_children():
            self.tabla.delete(item)

        clientes = ClienteDAO.seleccionar()
        for cliente in clientes:
            self.tabla.insert(
                "",
                tk.END,
                values=(
                    cliente.id,
                    cliente.nombre,
                    cliente.apellido,
                    cliente.membresia,
                ),
            )

        self.limpiar_datos()

    def limpiar_datos(self):
        self.id_cliente = None
        self.limpiar_formulario()

    def limpiar_formulario(self):
        self.nombre_t.delete(0, tk.END)
        self.apellido_t.delete(0, tk.END)
        self.membresia_t.delete(0, tk.END)


if __name__ == "__main__":
    app = App()
    app.mainloop()
