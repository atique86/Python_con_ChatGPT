# Programa: Ejemplo de la función zip en Python
# Descripción: Este programa demuestra el uso de la función zip para combinar dos listas en una lista de tuplas.

# Listas de ejemplo
nombres = ["Ana", "Luis", "Carlos"]
edades = [25, 30, 22]
ciudades = ["Madrid", "Barcelona", "Valencia"]

# Usando zip para combinar las listas
personas = zip(nombres, edades, ciudades)
# Convertir el objeto zip a una lista de tuplas
lista_personas = list(personas)
print("Lista de personas (nombre, edad, ciudad):")
for persona in lista_personas:
    print(persona)

# En la función zip, si las listas tienen diferentes longitudes,
# la combinación se detiene al alcanzar el final de la lista más corta.
