# kwargs - keyword arguments
print(' **** Argumentos variables por llaves **** ')

def superheroe_superpoderes(nombre, *args, **kwargs):
    print(f'Superheroe: {nombre} - {args}. Mas info: {kwargs}')

# Llamamos la función
superheroe_superpoderes('Spiderman', 'Instinto Aracnido', edad = 17, empresa = 'Marvel')
superheroe_superpoderes('Ironman', 'Armadura', edad = 45)

# Es opcional enviar argumentos variables
superheroe_superpoderes('Juan Perez', personalidad = 'Buena onda')
