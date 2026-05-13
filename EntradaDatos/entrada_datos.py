""" # Programa: Entrada de datos por consola en Python

from random import randint


nombre = input("Por favor, ingrese su nombre: ")
edad = input("Por favor, ingrese su edad: ")

# Se muestran los datos ingresados
print(f'Hola, {nombre}! Bienvenido/a al programa de entrada de datos.')
print(f'Su edad es: {edad} años.')
print(f'En un año usted tendrá: {int(edad) + 1} años.') # Convertir edad a entero para sumar 1

numero_usuario = input("Ingrese un número para abrir el cofre: ")
numero_entero = int(numero_usuario)  # Convertir la entrada a entero
numero_secreto = randint(0,1)  # Número secreto entre 0 y 1
resultado_logico = bool(numero_secreto)
print('¿El cofre magico se ha abierto?:', resultado_logico) """


entrada_vip = False
entrada_general = False
edad = 25

if entrada_vip:
    print('Puede ingresar directamente')
elif entrada_general and int(edad) >= 18:
    print('Puede ingresar mostrando identificación')
else:
    print('No puede ingresar')