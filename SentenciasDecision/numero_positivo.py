# Programa para revisar si un número ingresado por el usuario es positivo

print('\n **** Revisión de número positivo **** ')

# Solicitar al usuario que ingrese un número
numero = int(input('Ingrese un número: '))

# Verificar si el número es positivo
if numero > 0:
    print(f'El número {numero} es positivo.')
elif numero < 0:
    print(f'El número {numero} es negativo.')
else:
    print(f'El número es cero.')
