# Ejemplo de iteración sobre listas en Python
print("\n**** Ejemplo de iteración sobre listas en Python ****")

# Crear una lista de nombres
nombres = ["Ana", "Luis", "Carlos", "Marta", "Sofía"]

print("\nLista de nombres:")
print(nombres)

# Iterar sobre la lista usando un bucle for
print("\nIterando sobre la lista de nombres:")
for nombre in nombres:
    print("Hola,", nombre + "!")
    
# Iterar sobre la lista usando índices
print("\nIterando sobre la lista de nombres usando índices:")
for i in range(len(nombres)):
    print("Nombre en la posición", i, "es", nombres[i]) 

# Lista heterogénea
mixta = [1, "dos", 3.0, True, None]
print("\nLista heterogénea:")
print(mixta)

# Iterar sobre la lista heterogénea
print("\nIterando sobre la lista heterogénea:")
for elemento in mixta:
    print("Elemento:", elemento)

