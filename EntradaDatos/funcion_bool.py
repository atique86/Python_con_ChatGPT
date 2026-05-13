# Programa: Ejemplo de la función bool()  y falsy en Python

# Convertir diferentes valores a booleano usando la función bool()
print(bool(10))          # True, cualquier número distinto de cero es True
print(bool(0))           # False, cero es False
print(bool('Hola'))     # True, cadena no vacía es True
print(bool(''))         # False, cadena vacía es False
print(bool(set(['mora','uva']))) # True, conjunto no vacío es True
print(bool(set()))      # False, conjunto vacío es False
print(bool({1, 2, 3}))   # True, conjunto no vacío es True
print(bool({'clave': 'valor'}))  # True, diccionario no vacío es True
print(bool({}))         # False, diccionario vacío es False
print(bool([1, 2, 3]))   # True, lista no vacía es True
print(bool([]))         # False, lista vacía es False
print(bool(None))       # False, None es False
