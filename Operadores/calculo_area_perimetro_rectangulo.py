# Programa para calcular el área y perímetro de un rectángulo
print('\n **** Cálculo de Área y Perímetro de un Rectángulo **** ')

# Solicitar al usuario que ingrese la longitud y el ancho del rectángulo
altura = float(input('Ingrese la altura del rectángulo: '))
ancho = float(input('Ingrese el ancho del rectángulo: '))

# Calcular el área del rectángulo
area = altura * ancho

# Calcular el perímetro del rectángulo
perimetro = 2 * (altura + ancho)

# Mostrar los resultados
print(f'El área del rectángulo es: {area}')
print(f'El perímetro del rectángulo es: {perimetro}')
