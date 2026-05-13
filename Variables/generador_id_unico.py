# Sistema que genera un ID Unico obteniendo valores de los datos ingresados
# Obtener los datos requeridos
import random

print(" **** Sistema Generador de ID Unico **** ")
nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")
anio_nacimiento = input("Ingrese su año de nacimiento (YYYY): ")

# Obtener las dos primera letras del nombre y convertir a mayúsculas
letras_nombre = nombre[0:2].upper()
# Obtener las dos primeras letras del apellido y convertir a mayúsculas
letras_apellido = apellido[0:2].upper()
# Obtener los dos ultimos digitos del año nacimiento
ultimos_digitos_anio = anio_nacimiento[-2:]
# Generar número aleatorio de 4 dígitos
numero_aleatorio = str(random.randint(1000, 9999))

# Concatenar los valores obtenidos
id_unico = letras_nombre + letras_apellido + ultimos_digitos_anio + numero_aleatorio
print(f'''\nHola {nombre}, 
su ID Unico generado por el sistema es: {id_unico}
¡Felicidades!
''')
