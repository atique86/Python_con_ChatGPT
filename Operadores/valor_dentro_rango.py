# Programa para determinar si un valor ingresado está dentro de un rango específico
print('\n **** Verificación de Valor Dentro de Rango **** ')

# Definir el rango
VALOR_MINIMO = 0
VALOR_MAXIMO = 5

# Solicitar al usuario que ingrese un valor
valor_ingresado = int(input(f'Ingrese un valor entre {VALOR_MINIMO} y {VALOR_MAXIMO}: '))

# Verificar si el valor está dentro del rango usando operadores lógicos
# esta_dentro_rango = (valor_ingresado >= VALOR_MINIMO) and (valor_ingresado <= VALOR_MAXIMO)
esta_dentro_rango = (VALOR_MINIMO <= valor_ingresado <= VALOR_MAXIMO) # Forma simplificada

print('¿El valor ingresado está dentro del rango?: ', esta_dentro_rango)