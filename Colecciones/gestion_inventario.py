# Programa para gestionar el inventario de productos utilizando una lista y diccionarios en Python.
# Crear la lista de productos
print('\n **** Gestión de Inventario **** ')
inventario = []

# Cada producto es un diccionario con claves: 'id', 'nombre', 'cantidad', 'precio'
# El ID del producto debe ser único y autoincremental
ultimo_id = 0
# Solicitar al usuario que ingrese la cantidad de productos a agregar
cantidad_productos = int(input('Ingrese la cantidad de productos a agregar al inventario: '))
for _ in range(cantidad_productos):
    ultimo_id += 1
    print(f'\nIngresando datos para el producto con ID {ultimo_id}:')
    nombre = input('Ingrese el nombre del producto: ')
    cantidad = int(input('Ingrese la cantidad del producto: '))
    precio = float(input('Ingrese el precio del producto: '))
    
    producto = {
        'id': ultimo_id,
        'nombre': nombre,
        'cantidad': cantidad,
        'precio': precio
    }
    inventario.append(producto) # Agregar el producto al inventario
    
# Imprimir la información de cada producto en el inventario
print(f'\nInformación del inventario:')
for producto in inventario:
    print(f'ID: {producto["id"]}, Nombre: {producto["nombre"]}, Cantidad: {producto["cantidad"]}, Precio: {producto["precio"]}')   

# Buscar un producto por su ID
id_buscar = int(input('\nIngrese el ID del producto a buscar: '))
producto_encontrado = None
for producto in inventario:
    if producto['id'] == id_buscar:
        producto_encontrado = producto
        break
if producto_encontrado:
    print(f'''Producto encontrado: 
          ID: {producto_encontrado["id"]}
          Nombre: {producto_encontrado["nombre"]}
          Cantidad: {producto_encontrado["cantidad"]}
          Precio: {producto_encontrado["precio"]}
          ''')
else:
    print(f'El producto con ID {id_buscar} no fue encontrado en el inventario.')
