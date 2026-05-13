# Crear programa donde el cliente puede comprar snacks de una lista inicial
# Mostrar menú
# Opción 1: Mostrar inventario - Este inventario se realiza usando listas y diccionarios
# Opción 2: Comprar snacks
# Opción 2.1: Buscar producto por ID
# Opción 3: Mostrar el ticket de compra - Debe mostrar los productos comprados con su precio individual y el total a pagar
# Opción 4: Salir

inventario_snacks = [
    {'id': 1, 'nombre': 'Papas Fritas', 'precio': 1.50, 'cantidad': 20},
    {'id': 2, 'nombre': 'Galletas', 'precio': 0.99, 'cantidad': 30},
    {'id': 3, 'nombre': 'Chocolate', 'precio': 1.25, 'cantidad': 15},
    {'id': 4, 'nombre': 'Refresco', 'precio': 1.00, 'cantidad': 25}
]

def mostrar_menu():
    print("""\n**** Máquina de Snacks ****
    1. Mostrar Snacks
    2. Comprar snacks
    3. Mostrar ticket de compra
    4. Salir""")
    opcion = input("Seleccione una opción (1-4): ")
    return opcion

def mostrar_snacks():
    print("\n**** Inventario de Snacks ****")
    for producto in inventario_snacks:
        print(f"ID: {producto['id']}, Nombre: {producto['nombre']}, Precio: ${producto['precio']}, Cantidad: {producto['cantidad']}")
        
def comprar_snack(ticket_compra):
    print("\n**** Comprar Snack ****")
    id_producto = int(input("Ingrese ID del snack a comprar: "))
    for producto in inventario_snacks:
        if producto['id'] == id_producto:
            if producto['cantidad'] > 0:
                ticket_compra.append(producto)
                producto['cantidad'] -= 1
                print(f"Producto agregado: ID: {producto['id']}  - {producto['nombre']} - Precio: ${producto['precio']}")
            else:
                print("Lo siento, este snack está agotado.")
            return
    print("Snack no encontrado.")
    
def mostrar_ticket(ticket_compra):
    print("""\n**** Ticket de Venta ****
Producto / Precio""")
    total = 0
    for producto in ticket_compra:
        print(f" - {producto['nombre']} / ${producto['precio']}")
        total += producto['precio']
    print(f"Total a pagar: ${total:.2f}")
    
def main():
    ticket_compra = []
    while True:
        opcion = mostrar_menu()
        if opcion == '1':
            mostrar_snacks()
        elif opcion == '2':
            comprar_snack(ticket_compra)
        elif opcion == '3':
            mostrar_ticket(ticket_compra)
        elif opcion == '4':
            print("Gracias por usar la máquina de snacks. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Por favor, seleccione una opción del 1 al 4.")
            
if __name__ == '__main__':
    main()