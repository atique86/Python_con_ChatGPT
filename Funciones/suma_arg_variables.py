print(' *** Suma con Argumentos Variables **** ')

# Función sumar que acepta argumentos variables
def sumar(*args):
    total = 0
    for numero in args:
        total += numero
    return total

# Llamar la función con diferentes números de argumentos
resultado1 = sumar(10, 20, 30, 40, 50, 60, 70, 123)
print(f'Resultado de la suma: {resultado1}')