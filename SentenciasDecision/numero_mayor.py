# Programa para determinar el número mayor entre dos números ingresados por el usuario
print('\n **** El mayor de 2 números **** ')

# Solicitar al usuario que ingrese dos números
numero1 = int(input('Ingrese el primer número: '))
numero2 = int(input('Ingrese el segundo número: '))

# Comparar los números y determinar el mayor
if numero1 > numero2:
    print(f'El número mayor es: {numero1}')
elif numero2 > numero1:
    print(f'El número mayor es: {numero2}')
else:
    print('Ambos números son iguales.')

# El mayor de dos números usando el operador ternario
mayor = "Número 1 es mayor" if numero1 > numero2 else "Número 2 es mayor" 
print(f'Usando operador ternario: {mayor}')