# Ejercicio para practicar el uso de diccionarios en Python
print('\n **** Diccionarios en Python **** ')

# Definir un diccionario que almacena información de estudiantes
persona = {
    'nombre': 'Ana',
    'edad': 22,
    'ciudad': 'Madrid'
}
#estudiantes = {}

print(f'Información de la persona: {persona}')
# Acceder a los elementos del diccionario
print(f'Nombre: {persona["nombre"]}')
print(f'Edad: {persona["edad"]}')
print(f'Ciudad: {persona["ciudad"]}')

# Modificar un valor en el diccionario
persona['edad'] = 26
print(f'Información actualizada de la persona: {persona}')

# Agregar un nuevo elemento al diccionario
persona['profesion'] = 'Ingeniero'
print(f'Información actualizada de la persona (profesión): {persona}')

# Eliminar un elemento del diccionario
del persona['ciudad']
print(f'Información actualizada de la persona (sin ciudad): {persona}')

# Iterar los elementos del diccionario(clave-valor)
print(f'\nIterando sobre los elementos del diccionario:')
for clave, valor in persona.items():
    print(f'Clave: {clave}, Valor: {valor}')


# Solicitar al usuario que ingrese la cantidad de estudiantes a agregar
""" cantidad = int(input('Ingrese la cantidad de estudiantes a agregar: '))
for _ in range(cantidad):
    nombre = input('Ingrese el nombre del estudiante: ')
    edad = int(input('Ingrese la edad del estudiante: '))
    ciudad   = input('Ingrese la ciudad de origen del estudiante: ')
    estudiantes[nombre] = {'edad': edad, 'ciudad': ciudad} """
    
# Imprimir la información de cada estudiante
""" print(f'\nInformación de los estudiantes:')
for nombre, info in estudiantes.items():
    print(f'Nombre: {nombre}, Edad: {info["edad"]}, Ciudad: {info["ciudad"]}') """