# Sistema para convertir calificaciones numéricas a letras
print('\n **** Sistema de calificaciones **** ')

# Solicitar al usuario que ingrese una calificación numérica
calificacion_numerica = float(input('Ingrese la calificación numérica (Entre 0 y 10): '))

# Determinar la calificación en letras según la escala
if calificacion_numerica >= 9 and calificacion_numerica <= 10:
    calificacion_letra = 'A'
elif calificacion_numerica >= 8 and calificacion_numerica < 9:
    calificacion_letra = 'B'
elif calificacion_numerica >= 7 and calificacion_numerica < 8:
    calificacion_letra = 'C'
elif calificacion_numerica >= 6 and calificacion_numerica < 7:
    calificacion_letra = 'D'
elif calificacion_numerica >= 0 and calificacion_numerica < 6:
    calificacion_letra = 'F'
else:
    calificacion_letra = 'Calificación inválida. Por favor, ingrese un valor entre 0 y 10.'
    
# Mostrar la calificación en letras al usuario
print(f'La calificación en letras correspondiente a {calificacion_numerica} es: {calificacion_letra}')

