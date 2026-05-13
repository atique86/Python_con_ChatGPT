# Set (conjunto)

print(' **** Manejo de Sets **** ')

# Crear conjunto
mi_set = {1, 2, 3, 4, 5, 4}

print (f'Mi set: {mi_set}')

# Agregar elementos al conjunto
mi_set.add(6)
mi_set.add(8)

#Intentar agregar un elemento duplicado
mi_set.add(2)

print(f'Mi set 2: {mi_set}')

#Eliminar un elemento
mi_set.remove(4)
print(f'Mi set remove: {mi_set}')

# Iterar elementos del set
for elemento in mi_set:
    print(elemento, end = ' ')

# Comprobar si existe un elemento en el set
print(f'\n{4 in mi_set}') # Comprobar si el 4 existe en el conjunto
print(f'\n{2 in mi_set}') # Comprobar si el 2 existe en el conjunto

# Obtener la longitud del conjunto
print(f'La longitud del conjunto es: {len(mi_set)}')