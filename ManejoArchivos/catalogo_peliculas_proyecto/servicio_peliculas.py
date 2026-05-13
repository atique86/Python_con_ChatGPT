import os.path
from pelicula import Pelicula

class ServicioPeliculas:
    
    NOMBRE_ARCHIVO = 'pelicula.txt'
    
    def __init__(self):
        self.peliculas = []
        if os.path.exists(self.NOMBRE_ARCHIVO):
            self.peliculas = self.cargar_peliculas_desde_archivo()
            
    def cargar_peliculas_desde_archivo(self):
        peliculas = []
        try:
            with open(self.NOMBRE_ARCHIVO, 'r', encoding='utf-8') as archivo:
                for linea in archivo:
                    id_pelicula, titulo = linea.strip().split(',')
                    peliculas.append(Pelicula(titulo, int(id_pelicula)))
        except Exception as e:
            print(f'Error al cargar las películas desde el archivo: {e}')
        return peliculas
    
    def guardar_peliculas_en_archivo(self):
        try:
            with open(self.NOMBRE_ARCHIVO, 'w', encoding='utf-8') as archivo:
                for pelicula in self.peliculas:
                    archivo.write(pelicula.escribir_pelicula() + '\n')
        except Exception as e:
            print(f'Error al guardar las películas en el archivo: {e}')
    
    def agregar_pelicula(self, titulo):
        pelicula = Pelicula(titulo)
        self.peliculas.append(pelicula)
        self.guardar_peliculas_en_archivo()
        print(f'Película "{titulo}" agregada al catálogo')
        
    def listar_peliculas(self):
        print("Películas en el catálogo:")
        if not self.peliculas:
            print("No hay películas en el catálogo.")
            return
        for pelicula in self.peliculas:
            print(pelicula)
            
    def eliminar_peliculas(self):
        if os.path.exists(self.NOMBRE_ARCHIVO):
            try:
                os.remove(self.NOMBRE_ARCHIVO)
                self.peliculas = []
                Pelicula.contador_peliculas = 0
                print("Catálogo de películas eliminado.")
            except Exception as e:
                print(f'Error al eliminar el catálogo de películas: {e}')
        else:
            print("No hay un catálogo de películas para eliminar.")
    