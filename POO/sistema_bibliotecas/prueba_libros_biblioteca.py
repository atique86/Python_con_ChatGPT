from biblioteca import Biblioteca
from libro import Libro

print(' **** Sistema de Bibliotecas **** ')

# Crear una instancia de una biblioteca
biblioeteca1 = Biblioteca('Biblioteca Central de Bogotá')

# Agregar 15 libros a la biblioteca
biblioeteca1.agregar_libro(Libro('Cien Años de Soledad', 'Gabriel García Márquez', 'Realismo Mágico'))
biblioeteca1.agregar_libro(Libro('Don Quijote de la Mancha', 'Miguel de Cervantes', 'Novela'))
biblioeteca1.agregar_libro(Libro('La Sombra del Viento', 'Carlos Ruiz Zafón', 'Misterio'))
biblioeteca1.agregar_libro(Libro('El Amor en los Tiempos del Cólera', 'Gabriel García Márquez', 'Romance'))
biblioeteca1.agregar_libro(Libro('1984', 'George Orwell', 'Distopía'))
biblioeteca1.agregar_libro(Libro('Ficciones', 'Jorge Luis Borges', 'Cuento'))
biblioeteca1.agregar_libro(Libro('Rayuela', 'Julio Cortázar', 'Novela'))
biblioeteca1.agregar_libro(Libro('El Aleph', 'Jorge Luis Borges', 'Cuento'))
biblioeteca1.agregar_libro(Libro('La Ciudad y los Perros', 'Mario Vargas Llosa', 'Novela'))
biblioeteca1.agregar_libro(Libro('Pedro Páramo', 'Juan Rulfo', 'Realismo Mágico'))
biblioeteca1.agregar_libro(Libro('El Principito', 'Antoine de Saint-Exupéry', 'Fábula'))
biblioeteca1.agregar_libro(Libro('Crónica de una Muerte Anunciada', 'Gabriel García Márquez', 'Novela'))
biblioeteca1.agregar_libro(Libro('La Casa de los Espíritus', 'Isabel Allende', 'Realismo Mágico'))
biblioeteca1.agregar_libro(Libro('El Tunel', 'Ernesto Sabato', 'Novela'))
biblioeteca1.agregar_libro(Libro('La Fiesta del Chivo', 'Mario Vargas Llosa', 'Novela'))

# Buscar libros por autor
libros_gabriel = biblioeteca1.buscar_libros_por_autor('Gabriel García Márquez')
print(f'\nLibros de Gabriel García Márquez en la biblioteca:')
for libro in libros_gabriel:
    print(f'Título: {libro.titulo}, Género: {libro.genero}')
    
# Mostrar libros por género
biblioeteca1.mostrar_libros_por_genero('Novela')

# Mostrar todos los libros en la biblioteca
biblioeteca1.mostrar_todos_los_libros()

# Mostrar un libro específico por título
print('\nBuscar libros por título:')
biblioeteca1.mostrar_libro_por_titulo('1984')
biblioeteca1.mostrar_libro_por_titulo('El Código Da Vinci')
