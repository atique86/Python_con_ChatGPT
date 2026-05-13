from pelicula import Pelicula
from servicio_peliculas import ServicioPeliculas


class AppCatalogoPeliculas:
    
    def __init__(self):
        self.servicio_peliculas = ServicioPeliculas()
        
    def mostrar_menu(self):
        print(' *** Catalogo de Peliculas ****' )
        while True:
            try:
                print('''Opciones:
                1. Agregar pelicula
                2. Listar peliculas
                3. Eliminar archivo de peliculas
                4. Salir''')
                opcion = int(input('Seleccione una opcion: '))
                if opcion == 1:
                    titulo = input('Ingrese el titulo de la pelicula: ')
                    pelicula = Pelicula(titulo)
                    self.servicio_peliculas.agregar_pelicula(pelicula)
                elif opcion == 2:
                    self.servicio_peliculas.listar_peliculas()
                elif opcion == 3:
                    self.servicio_peliculas.eliminar_archivo_peliculas()
                elif opcion == 4:
                    print('Saliendo del programa...')
                    break
                else:
                    print('Opcion no valida, intente de nuevo.')
            except ValueError:
                print('Entrada no valida, por favor ingrese un numero.')
            except Exception as e:
                print(f'Ocurrio un error: {e}')
                
if __name__ == '__main__':
    app = AppCatalogoPeliculas()
    app.mostrar_menu()
