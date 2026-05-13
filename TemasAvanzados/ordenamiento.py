# Ejemplo de ordenamiento en Python
# Descripción: Este programa demuestra diferentes métodos de ordenamiento en Python.

print("\n**** Ejemplo de ordenamiento en Python ****")

# Sintaxis básica de ordenamiento usando sorted(iterable, key=None, reverse=False)
numeros = [5, 2, 9, 1, 5, 6]
print("Lista original de números:", numeros)
numeros_ordenados = sorted(numeros)
print("Lista ordenada de números:", numeros_ordenados)

empleados = ["Ana", "Carlos", "Luis", "Beatriz"]
print("\nLista original de empleados:", empleados)
empleados_ordenados = sorted(empleados)
print("Lista ordenada de empleados:", empleados_ordenados)

# Ordenamiento con el parámetro reverse=True
numeros_ordenados_desc = sorted(numeros, reverse=True)
empleados_ordenados_desc = sorted(empleados, reverse=True)
print("\nLista de números ordenada en orden descendente:", numeros_ordenados_desc)
print("Lista de empleados ordenada en orden descendente:", empleados_ordenados_desc)

# Ordenar un diccionario (una llave) usando sorted()
empleador_dict = [
    {"nombre": "Zara", "edad": 28},
    {"nombre": "Carlos", "edad": 25},
    {"nombre": "Luis", "edad": 30},
    {"nombre": "Beatriz", "edad": 50}   
]
print("\nLista original de empleados con edades:", empleador_dict)
# Ordenar por nombre
empleados_ordenados_nombre = sorted(empleador_dict, key=lambda x: x["nombre"])
print("Lista de empleados ordenada por nombre:", empleados_ordenados_nombre)
# Ordenar por edad
empleados_ordenados_edad = sorted(empleador_dict, key=lambda x: x["edad"])
print("Lista de empleados ordenada por edad:", empleados_ordenados_edad)