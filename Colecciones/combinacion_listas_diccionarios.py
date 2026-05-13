# Ejemplo de combinación de listas y diccionarios en Python
print(' **** Combinacion Listas y Diccionarios **** ')

personas = [
    {
        'nombre': 'Juan',
        'apellido': 'Pérez',
        'edad': 28
        },
    {
        'nombre': 'María',
        'apellido': 'Gómez',
        'edad': 34
    },
    {
        'nombre': 'Luis',
        'apellido': 'Rodríguez',
        'edad': 22
    }
]

# Imprimir la información de cada persona
print(f'\nInformación de las personas:')
print(personas)

# Acceder a un diccionario específico en la lista
print(f'''Nombre: {personas[0].get('nombre')}
Apellido: {personas[0].get('apellido')}
Edad: {personas[0].get('edad')}

Nombre: {personas[2].get('nombre')}
Apellido: {personas[2].get('apellido')}
Edad: {personas[2].get('edad')}
''')

# Recorrer los elementos de la lista e imprimir la información de cada persona
for contador, persona in enumerate(personas):
    print(f'''Persona {contador} 
          Nombre: {persona["nombre"]}
          Apellido: {persona["apellido"]}
          Edad: {persona["edad"]}
          ''')