print(' **** Regresar una tupla con varios valores desde una función **** ')

# Definición de la función que regresa varios valores
def persona_mayusculas(nombre, apellido, edad):
    """Función que recibe nombre, apellido y edad, y regresa los valores en mayúsculas."""
    return nombre.upper(), apellido.upper(), edad

# Llamada a la función y captura de los valores regresados
nombre, apellido, edad = persona_mayusculas('Sandra', 'Jimenez', 42)
print(f'Resultado de la persona: nombre = {nombre}, apellido = {apellido}, edad = {edad}')
