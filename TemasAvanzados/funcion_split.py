# Programa: Ejemplo de la función split en Python
# Descripción: Este programa demuestra el uso de la función split para dividir una cadena en una lista de palabras.

# Cadena de ejemplo
frase = "Python es un lenguaje de programación muy popular"
# Usando split para dividir la cadena en palabras
palabras = frase.split()
print("Lista de palabras:")
for palabra in palabras:
    print(palabra)
# En la función split, por defecto, se divide la cadena en espacios en blanco.

# Función find para buscar una subcadena
subcadena = "lenguaje"
indice = frase.find(subcadena)
if indice != -1:
    print(f"\nLa subcadena '{subcadena}' se encuentra en el índice: {indice}")
else:
    print(f"\nLa subcadena '{subcadena}' no se encontró en la frase.")

# Funcíon replace para reemplazar una subcadena
nueva_frase = frase.replace("popular", "poderoso")
print("\nFrase modificada:")
print(nueva_frase)

# Multiplicación de cadenas
repetida = "Hola! " * 3
print("\nCadena repetida:")
print(repetida)

# Función strip para eliminar espacios en blanco al inicio y al final
frase_con_espacios = "   Espacios al inicio y al final   "
print("\nFrase original con espacios:")
print(f"'{frase_con_espacios}'")
frase_sin_espacios = frase_con_espacios.strip()
print("Frase sin espacios:")
print(f"'{frase_sin_espacios}'")