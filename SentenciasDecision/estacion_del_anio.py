# Programa para identificar la estación del año según el mes ingresado por el usuario
print('\n **** Estación del año **** ')

# Solicitar al usuario que ingrese el mes (valor numérico del 1 al 12)
mes = int(input('Ingrese el número del mes (1-12): '))

# Determinar la estación del año según el mes
if mes == 1 or mes == 2 or mes == 12:
    estacion = 'Invierno'
elif mes >= 3 and mes <= 5:
    estacion = 'Primavera'
elif mes >= 6 and mes <= 8:
    estacion = 'Verano'
elif mes >= 9 and mes <= 11:
    estacion = 'Otoño'
else:
    estacion = 'Mes inválido. Por favor, ingrese un número entre 1 y 12.'

# Mostrar la estación del año al usuario
print(f'La estación del año correspondiente al mes {mes} es: {estacion}')
