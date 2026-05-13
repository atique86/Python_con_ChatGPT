# Ejercicio para dibujar un triángulo simétrico con asteriscos usando ciclos anidados.
print("\n**** Dibujo de un triángulo simétrico con asteriscos ****\n")

# Solicitar la altura del triángulo
altura = int(input("Ingrese la altura del triángulo (número de filas): "))

# Dibujar el triángulo simétrico
for i in range(1, altura + 1):
    # Imprimir espacios a la izquierda
    for j in range(altura - i):
        print(" ", end="")
    # Imprimir los asteriscos
    for k in range(2 * i - 1):
        print("*", end="")
    print()  # Salto de línea después de cada fila

# Fin del programa
