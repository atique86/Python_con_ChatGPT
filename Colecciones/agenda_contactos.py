# Programa para crear una agenda de contactos utilizando diccionarios en Python.
print('\n **** Agenda de Contactos **** ')

# Definir un diccionario que almacena información de contactos
agenda_contactos = {
    "Carlos": {
        "telefono": "313-555-1234",
        "email": "carlos.perez@mail.com",
        "direccion": "Calle Falsa 123"
    },
    "Ana": {
        "telefono": "313-555-5678",
        "email": "ana@mail.com",
        "direccion": "Avenida Siempre Viva 456"
    },
    "Luis": {
        "telefono": "313-555-8765",
        "email": "luis@mail.com",
        "direccion": "Boulevard Central 789"
    }
}

# Imprimir la información de cada contacto
print(f'Información de los contactos en la agenda: {agenda_contactos}' )

# Acceder a los detalles de un contacto específico
print(f'''Detalles de contacto de Ana:
    Teléfono: {agenda_contactos["Ana"]["telefono"]}
    Email: {agenda_contactos["Ana"]["email"]}
    Dirección: {agenda_contactos["Ana"]["direccion"]}
''')

# Agregrar un nuevo contacto a la agenda
agenda_contactos["María"] = {
    "telefono": "313-555-4321",
    "email": "maria@mail.com",
    "direccion": "Calle Nueva 101"
}
print(f'Contacto María agregado. Información actualizada de la agenda: {agenda_contactos}')

# Eliminar un contacto de la agenda
del agenda_contactos["Luis"]
print(f'\nContacto Luis eliminado. Información actualizada de la agenda: {agenda_contactos}')
# Usando el metodo pop para eliminar un contacto|
agenda_contactos.pop("Ana")
print(f'\nContacto Ana eliminado usando pop. Información actualizada de la agenda: {agenda_contactos}')

# Mostrar todos los contactos en la agenda
print('\n ---- Lista de Contactos ----')
for nombre, detalles in agenda_contactos.items():
    print(f'Nombre: {nombre}, Teléfono: {detalles["telefono"]}, Email: {detalles["email"]}, Dirección: {detalles["direccion"]}')
    
