# Ejemplos de operaciones con listas en Python
print("\n**** Ejemplos de operaciones con listas en Python ****")

# Crear una lista
mi_lista = [10, 20, 30, 40, 50]

print("\nLista original:")
print(mi_lista)

# Acceder a elementos de la lista por índice
print("\nAcceder a elementos por índice:")
print("Primer elemento:", mi_lista[0])
print("Tercer elemento:", mi_lista[2])
print("Último elemento:", mi_lista[-1])

# Modificar un elemento de la lista
mi_lista[1] = 25
print("\nLista después de modificar el segundo elemento:")
print(mi_lista)

# Agregar elementos a la lista
mi_lista.append(60) # Agrega al final
mi_lista.insert(2, 15) # Agrega en la posición 2
print("\nLista después de agregar elementos:")  
print(mi_lista)

# Eliminar elementos de la lista
mi_lista.remove(30) # Elimina el primer elemento con valor 30
del mi_lista[3] # Elimina el elemento en la posición 3
print("\nLista después de eliminar elementos:")
print(mi_lista)

# Longitud de la lista
print("\nLongitud de la lista:")
print(len(mi_lista))
