print("Comprensión de listas en Python")

# Filtrar solo los números pares y generar una nueva lista con ellos
numeros = range(1, 10+1)

# Sin usar comprensión de listas
numeros_pares = []
# Iterar sobre cada número en la lista original
for numero in numeros:
    # Verificar si el número es par
    if numero % 2 == 0:
        # Agregar el número par a la nueva lista
        numeros_pares.append(numero)
print("Números pares sin comprensión de listas:", numeros_pares)

# Usando comprensión de listas
numeros_pares_comprension = [numero for numero in numeros if numero % 2 == 0]
print("Números pares con comprensión de listas:", numeros_pares_comprension)