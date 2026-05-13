from snack import Snack
from servicio_snacks import ServicioSnacks

class MaquinaSnacksApp:
    def __init__(self):
        self.servicio_snacks = ServicioSnacks()
        self.productos = []
        
    def maquina_snacks(self):
        salir = False
        print("¡Bienvenido a la Máquina Expendedora de Snacks!")
        self.servicio_snacks.listar_snacks()
        while not salir:
            try:
                opcion = self.mostrar_menu()
                salir = self.ejecutar_opcion(opcion)
            except Exception as e:
                print(f"Ocurrió un error: {e}")
    
    def mostrar_menu(self):
        print('''Menú de opciones:
        1. Comprar Snack
        2. Mostrar ticket
        3. Agregar nuevo snack al inventario
        4. Inventario de snacks
        5. Salir
        ''')
        return int(input("Seleccione una opción: "))
        
    def ejecutar_opcion(self, opcion):
        if opcion == 1:
            self.comprar_snack()
        elif opcion == 2:
            self.mostrar_ticket()
        elif opcion == 3:
            self.agregar_nuevo_snack()
        elif opcion == 4:
            self.servicio_snacks.listar_snacks()
        elif opcion == 5:
            print("Gracias por usar la Máquina Expendedora de Snacks. ¡Hasta luego!")
            return True
        else:
            print(f"{opcion} no es una opción válida. Por favor, intente de nuevo.")
        return False
    
    def comprar_snack(self):
        try:
            id_snack = int(input("Ingrese el ID del snack que desea comprar: "))
            snacks = self.servicio_snacks.get_snacks()
            snack = next((snack for snack in snacks if snack.id_snack == id_snack), None)
            if snack:
                self.productos.append(snack)
                print(f"Ha seleccionado: {snack.nombre} por ${snack.precio:.2f}")
            else:
                print(f"No se encontró un snack con ID {id_snack}.")
        except ValueError:
            print("Por favor, ingrese un número válido para el ID del snack.")
            
    def mostrar_ticket(self):
        if not self.productos:
            print("No ha comprado ningún snack.")
            return
        total = sum(snack.precio for snack in self.productos)
        print("\n--- Ticket de Compra ---")
        for producto in self.productos:
            print(f"\t- {producto.nombre}: ${producto.precio:.2f}")
        print(f"\tTotal a pagar: ${total:.2f}")
        print("------------------------\n")
        self.productos.clear()  # Limpiar la lista después de mostrar el ticket
    
    def agregar_nuevo_snack(self):
        nombre = input("Ingrese el nombre del nuevo snack: ")
        precio = float(input("Ingrese el precio del nuevo snack: "))
        nuevo_snack = Snack(nombre, precio)
        self.servicio_snacks.agregar_snack(nuevo_snack)
        print(f"Snack '{nombre}' agregado exitosamente al inventario.")
        
# Programa principal
if __name__ == "__main__":
    app = MaquinaSnacksApp()
    app.maquina_snacks()    
    