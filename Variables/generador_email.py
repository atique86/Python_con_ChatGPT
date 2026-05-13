# Sistema generador de email
# Capturar datos del usuario
print(" **** Sistema Generador de Email **** ")
nombre = input("Ingrese su nombre: ")
apellido = input("Ingrese su apellido: ")

# Imprimir los datos capturados
print(f'''\nHola {nombre}, 
su email generado por el sistema es: {nombre.lower().strip()}.{apellido.lower().strip()}@miempresa.com
¡Felicidades!''')
