# Crear un programa para administrar una lista de suscriptores a un boletín informativo.
print('\n **** Boletin Informativo **** ')

# Definir el set inicial de suscriptores
# suscriptores = {} aqui se está definiendo un diccionario vacio
suscriptores = set()

# Solicitar al usuario que ingrese la cantidad de suscriptores a agregar
cantidad = int(input('Ingrese la cantidad de suscriptores a agregar: '))
for _ in range(cantidad):
    email = input('Ingrese el correo electrónico del nuevo suscriptor: ')
    suscriptores.add(email)

# Definir una lista que almacena tuplas de suscriptores
# suscriptores = {'luisa@mail.com', 'marcos@mail.com', 'elena@mail.com'}
print(f'Suscriptores actuales: {suscriptores}')

# Verificar si un nuevo suscriptor ya está en la lista
nuevo_suscriptor = input('\nIngrese el correo electrónico del nuevo suscriptor: ')
if nuevo_suscriptor in suscriptores:
    print(f'El correo {nuevo_suscriptor} ya está suscrito al boletín.')
else:
    suscriptores.add(nuevo_suscriptor)
    print(f'El correo {nuevo_suscriptor} ha sido agregado a la lista de suscriptores.')
    
# Eliminar un suscriptor
suscriptor_a_eliminar = input('\nIngrese el correo electrónico del suscriptor a eliminar: ')
if suscriptor_a_eliminar in suscriptores:
    suscriptores.remove(suscriptor_a_eliminar)
else:
    print(f'El correo {suscriptor_a_eliminar} no se encuentra en la lista de suscriptores.')    
print(f'Suscriptores actualizados: {suscriptores}')

# Verificar la cantidad total de suscriptores
print(f'\nCantidad total de suscriptores: {len(suscriptores)}')

# Mostrar todos los suscriptores
print('\n ---- Lista de suscriptores ----')
for suscriptor in suscriptores:
    print(f'- {suscriptor}')
