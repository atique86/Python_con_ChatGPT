# Importar la función sumar desde el módulo modulo_funcion_sumar
from modulo_funcion_sumar import sumar

# Función para sumar dos números
print(' ***** Función para Sumar Dos Números ***** ')

# Llamadas a la función sumar con diferentes pares de números
# arg1, arg2 = 5,10
# Solicitar al usuario que ingrese dos números
arg1 = int(input("Ingrese el primer número: "))
arg2 = int(input("Ingrese el segundo número: "))
suma1 = sumar(arg1, arg2)
print(f'La suma de {arg1} y {arg2} es: {suma1}')
