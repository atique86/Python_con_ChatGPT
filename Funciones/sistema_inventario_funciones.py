# Programa para crear un sistema de inventarios con funciones
# Mostrar menú
# Opción 1: Mostrar inventario - Este inventario se realiza usando listas y diccionarios
# Opción 2: Agregar producto
# Opción 3: Buscar producto por ID
# Opción 4: Salir

inventario = [
    {'id': 1, 'nombre': 'Laptop', 'precio':1500, 'cantidad': 10},
    {'id': 2, 'nombre': 'Mouse', 'precio':45.99, 'cantidad': 50},
    {'id': 3, 'nombre': 'Teclado', 'precio': 54.98,'cantidad': 30},
]

def mostrar_menu():
    print("""\n**** Sistema de Inventario (con funciones) ****
    1. Mostrar inventario
    2. Agregar producto
    3. Buscar producto por ID
    4. Salir""")
    opcion = input("Seleccione una opción (1-4): ")
    return opcion

def mostrar_inventario():
    print("\n**** Inventario Actual ****")
    for producto in inventario:
        print(f"ID: {producto['id']}, Nombre: {producto['nombre']}, Precio: ${producto['precio']}, Cantidad: {producto['cantidad']}")
        
def agregar_producto():
    print("\n**** Agregar Nuevo Producto ****")
    id_producto = int(input("Ingrese ID del producto: "))
    nombre_producto = input("Ingrese nombre del producto: ")
    precio_producto = float(input("Ingrese precio del producto: "))
    cantidad_producto = int(input("Ingrese cantidad del producto: "))
        
    nuevo_producto = {
        'id': id_producto,
        'nombre': nombre_producto,
        'precio': precio_producto,
        'cantidad': cantidad_producto
    }
    inventario.append(nuevo_producto)
    print("Producto agregado exitosamente.")
    
def buscar_producto_por_id():
    print("\n**** Buscar Producto por ID ****")
    id_buscar = int(input("Ingrese el ID del producto a buscar: "))
    for producto in inventario:
        if producto['id'] == id_buscar:
            print(f"Producto encontrado: ID: {producto['id']}, Nombre: {producto['nombre']}, Precio: ${producto['precio']}, Cantidad: {producto['cantidad']}")
            return
    print("Producto no encontrado.")
    
def main():
    while True:
        opcion = mostrar_menu()
        if opcion == '1':
            mostrar_inventario()
        elif opcion == '2':
            agregar_producto()
        elif opcion == '3':
            buscar_producto_por_id()
        elif opcion == '4':
            print("Saliendo del sistema de inventario. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Por favor, seleccione una opción del 1 al 4.")

if __name__ == '__main__':
    main()
