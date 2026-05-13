# Presentate
# Captura de los datos del usuario nombre completo, edad y país
nombre = input("Ingrese su nombre completo: ")
edad = int(input("Ingrese su edad: "))
pais = input("Ingrese su país de origen: ")

# Mostrar los datos capturados usando f-string
print(f'''\nHola, 
{nombre}
su edad es {edad} años y
proviene de {pais}''')