print(' **** Argumentos Variables ****')

# Definir la función
def superheroe_superpoderes(nombre, apellido, *args):
    print(f'Nombre: {nombre} {apellido} - {args}')

    # Iterar los superpoderes
    for superpoderes in args:
        print(f'Superpoder: {superpoderes}')
    print('')

# Llamar la función
superheroe_superpoderes('Spiderman', 'Parker', 'Instinto aracnido', 'Telaraña')
superheroe_superpoderes('Ironman', 'Stark', 'Armadura', 'Playboy', 'Millonario')

# Es opcional enviar argumentos variables
superheroe_superpoderes('Juan', 'Perez')
