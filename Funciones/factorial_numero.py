# Programa para calcular el factorial de un número usando recursividad

# Definir la función factorial de forma recursiva
def factorial(numero):
    # Caso base
    if numero == 0 or numero == 1:
        print(f'Factorial parcial de {numero} es 1')
        return 1
    else:
        factorial_parcial = numero * factorial(numero - 1)
        print(f'Factorial parcial de {numero} es {factorial_parcial}')
        return factorial_parcial
        
    
    
# Probar la función con un número dado
if __name__ == '__main__':
    # Solicitar al usuario un número
    numero = int(input('Ingrese un número para calcular su factorial: '))
    # Verificar que el número no sea negativo
    if numero < 0:
        print('El factorial no está definido para números negativos.')
    else:
        # Llamar la función factorial recursivo
        resultado = factorial(numero)
        print(f'El factorial de {numero} es {resultado}')
    