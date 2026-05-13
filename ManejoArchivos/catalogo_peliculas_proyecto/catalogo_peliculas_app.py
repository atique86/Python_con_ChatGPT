from pelicula import Pelicula
from servicio_peliculas import ServicioPeliculas

class CatalogoPeliculasApp:
    
    def __init__(self):
        self.servicio_peliculas = ServicioPeliculas()
        
    def catalogo_pelicula(self):
        salir = False
        print("Bienvenido al catálogo de películas")
        while not salir:
            try:
                opcion = self.mostrar_menu()
                salir = self.ejecutar_opcion(opcion)
            except ValueError:
                print("Opción no válida. Por favor, ingrese un número del 1 al 4.")
    
    def mostrar_menu(self):
        print('''Menú de opciones:
                1. Agregar película
                2. Listar películas
                3. Eliminar catalogo de películas
                4. Salir''')
        return int(input("Seleccione una opción: "))
    
    def ejecutar_opcion(self, opcion):
        if opcion == 1:
            titulo = input("Ingrese el título de la película: ")
            self.servicio_peliculas.agregar_pelicula(titulo)
        elif opcion == 2:
            self.servicio_peliculas.listar_peliculas()
        elif opcion == 3:
            self.servicio_peliculas.eliminar_peliculas()
        elif opcion == 4:
            print("Saliendo del catálogo de películas. ¡Hasta luego!")
            return True
        else:
            print("Opción no válida. Por favor, ingrese un número del 1 al 4.")
        return False
    
# Programa principal
if __name__ == "__main__":
    app = CatalogoPeliculasApp()
    app.catalogo_pelicula() 
    