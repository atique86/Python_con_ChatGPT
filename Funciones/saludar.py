print(' ***** Manejo de Funciones ***** ')
def saludar(nombre):
    """Función que saluda a la persona cuyo nombre se pasa como parámetro."""
    print(f'Hola, {nombre}. ¡Bienvenido!')
    return 'Terminó la ejecución de manera correcta.'
    
# Llamadas a la función saludar con diferentes nombres (la función ya debe estar definida arriba)
saludar('Ana')
saludar('Luis')
saludar('María')

argumento = 'Pedro'
valor_devuelto = saludar(argumento)
print(f'Valor devuelto de la función: {valor_devuelto}')
