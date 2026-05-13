class Biblioteca:
    def __init__(self, nombre):
        self.nombre = nombre
        self.libros = []

    # Metodo para agregar un libro a la biblioteca
    def agregar_libro(self, libro):
        self.libros.append(libro)
        
    # Metodo para buscar libros por autor
    def buscar_libros_por_autor(self, autor):
        libros_encontrados = [libro for libro in self.libros if libro.autor == autor]
        return libros_encontrados
    
    # Metodo para mostrar libros por genero
    def mostrar_libros_por_genero(self, genero):
        print(f'\nLibros del género {genero}:')
        for libro in self.libros:
            if libro.genero == genero:
                print(f'Título: {libro.titulo}, Autor: {libro.autor}')
                
    # Metodo para mostrar todos los libros en la biblioteca
    def mostrar_todos_los_libros(self):
        print(f'\nTodos los libros en la biblioteca {self.nombre}:')
        for libro in self.libros:
            print(f'Título: {libro.titulo}, Autor: {libro.autor}, Género: {libro.genero}')
            
    # Metodo para mostrar un libro específico por título
    def mostrar_libro_por_titulo(self, titulo):
        for libro in self.libros:
            if libro.titulo == titulo:
                print(f'Título: {libro.titulo}, Autor: {libro.autor}, Género: {libro.genero}')
                return
        print(f'Libro con título "{titulo}" no encontrado en la biblioteca {self.nombre}.')       
        