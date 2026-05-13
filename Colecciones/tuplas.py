# Ejemplo de uso de tuplas en Python
print("\n**** Ejemplo de uso de tuplas en Python ****")

# Crear una tupla
mi_tupla = (1, 2, 3, 4, 5)
print("\nTupla original:")
print(mi_tupla)
# La tuplas no pueden ser modificadas una vez creadas, además no tienen métodos para agregar o eliminar elementos.

# Iterar sobre la tupla
print("\nIterando sobre la tupla:")
for elemento in mi_tupla:
    print("Elemento:", elemento)
    
# Crear una tupla para representar coordenadas (x, y)
coordenadas = (10.5, 20.3)
# Acceder a los elementos de la tupla
print("\nCoordenadas:")
print("X:", coordenadas[0])
print("Y:", coordenadas[1])

# Acceder a elementos de la tupla por índice
print("\nAcceder a elementos por índice:")
print("Primer elemento:", mi_tupla[0])
print("Tercer elemento:", mi_tupla[2])
print("Último elemento:", mi_tupla[-1])

# Desempaquetado de tuplas
producto = ("Laptop", 1500.00, 5)
print("\nDesempaquetado de tuplas:")
print("Tupla Completa (Producto):", producto)
descripcion, precio, cantidad = producto
print("Descripción:", descripcion)
print("Precio:", precio)
print("Cantidad:", cantidad)

# Tuplas anidadas
tupla_anidada = (1, (2, 3), (4, 5))
print("\nTupla anidada:")
print(tupla_anidada)
print("Elemento interno:", tupla_anidada[1][0])  # Acceder al elemento 2


