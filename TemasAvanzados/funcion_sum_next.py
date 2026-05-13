# Programa: Ejemplo de la función sum() con next() en Python
# Descripción: Este programa demuestra cómo usar la función sum() junto con next() para sumar

print("\n**** Ejemplo de la función sum() con next() en Python ****")

# Definición de una lista de números
lista = [1, 2, 3, 4, 5]

# Suma de los elementos de la lista usando sum()
suma_total = sum(lista)
print("Suma total de la lista:", suma_total)

# Proporcionando un valor inicial
suma_total = sum(lista, 30)
print("Suma total de la lista con valor inicial 30:", suma_total)

# Uso de la función next()
iterador = iter(lista)

# Obtener el proximo elemento del iterador
print("Siguiente elemento del iterador:", next(iterador))
print("Siguiente elemento del iterador:", next(iterador))
print("Siguiente elemento del iterador:", next(iterador))
print("Siguiente elemento del iterador:", next(iterador))
print("Siguiente elemento del iterador:", next(iterador))
print("Siguiente elemento del iterador:", next(iterador))  # Esto generará una excepción StopIteration ya que no hay más elementos
