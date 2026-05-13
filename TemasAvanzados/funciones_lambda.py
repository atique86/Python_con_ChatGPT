# Programa: Ejemplo de funciones lambda en Python
# Descripción: Este programa demuestra el uso de funciones lambda para realizar operaciones simples.

print("\n**** Ejemplo de funciones lambda en Python ****")

# Función cuadrado sin usar Lambda
def cuadrado(x):
    return x ** 2
print("Cuadrado de 5 usando función normal:", cuadrado(5))

# Función cuadrado usando Lambda (anónima)
cuadrado_lambda = lambda x: x ** 2
print("Cuadrado de 5 usando función lambda:", cuadrado_lambda(5))

# Función map y lambda para aplicar una función a todos los elementos de una lista
numeros = [1, 2, 3, 4, 5]
cuadrados = list(map(lambda x: x ** 2, numeros))
print("\nLista de números:", numeros)
print("Lista de cuadrados:", cuadrados , "(usando map y lambda)")

# Función filter y lambda para filtrar elementos de una lista
numeros_pares = list(filter(lambda x: x % 2 == 0, numeros))
print("Números pares de la lista:", numeros_pares, "(usando filter y lambda)")

# Función reduce y lambda para reducir una lista a un solo valor (suma de todos los elementos)
from functools import reduce
suma_total = reduce(lambda x, y: x + y, numeros)
print("Suma total de los números de la lista:", suma_total, "(usando reduce y lambda)")