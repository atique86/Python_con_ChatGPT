# Programa: Ejemplo de generadores de expresiones en Python
print("\n**** Ejemplo de generadores de expresiones en Python ****")

generador = (x**2 for x in range(10) if x % 2 == 0)

for cuadrado_pares in generador:
    print(cuadrado_pares, end=" ")
print()  # Nueva línea
