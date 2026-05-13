# Programa: Ejemplo de generadores en Python
# Descripción: Este programa demuestra cómo crear y usar generadores en Python.

print("\n**** Ejemplo de generadores en Python ****")

# Definición de un generador simple que produce números del 1 al n
def generador_numeros(n):
    for i in range(1, n + 1):
        yield i
        
# Uso del generador
n = 5000
print(f"Generador de números del 1 al {n}:")
for numero in generador_numeros(n):
    print(numero, end=" ")
print()  # Nueva línea