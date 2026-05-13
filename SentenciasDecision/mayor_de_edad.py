# Programa para determinar si una persona es mayor de edad
print('\n **** Verificación de mayor de edad **** ')

# Crear y asignar una costante para la edad legal
EDAD_LEGAL = 18

# Solicitar al usuario que ingrese su edad
edad_usuario = int(input('Por favor, ingrese su edad: '))

# Verificar si el usuario es mayor de edad
if edad_usuario >= EDAD_LEGAL:
    print(f'La persona con {edad_usuario} años es mayor de edad.')
else:
    print(f'La persona con {edad_usuario} años es menor de edad.')
