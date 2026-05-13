# Programa para administrar una lista de reproducción de música
print("\n**** Programa para administrar una lista de reproducción de música ****")

# Crear una lista de reproducción vacía
lista_reproduccion = []

# Solicitar al usuario que ingrese la cantidad de canciones a agregar
num_canciones = int(input("\n¿Cuántas canciones desea agregar a la lista de reproducción? "))
for i in range(num_canciones):
    cancion = input(f"Ingrese el nombre de la canción {i + 1}: ")
    lista_reproduccion.append(cancion)
    
# Mostrar la lista de reproducción actual en orden alfabético
print("\nLista de reproducción actual (ordenada alfabéticamente):")
for cancion in sorted(lista_reproduccion):
    print("-", cancion)
    
