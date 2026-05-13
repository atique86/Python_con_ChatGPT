class Pelicula:

    contador_peliculas = 0

    def __init__(self, titulo, id_pelicula=None):
        if id_pelicula is None:
            Pelicula.contador_peliculas += 1
            self._id_pelicula = Pelicula.contador_peliculas
        else:
            self._id_pelicula = id_pelicula
            Pelicula.contador_peliculas = max(Pelicula.contador_peliculas, id_pelicula)

        self.titulo = titulo

    def __str__(self):
        return f'Pelicula[ID: {self.id_pelicula}, Titulo: {self.titulo}]'

    @property
    def id_pelicula(self):
        return self._id_pelicula

    @property
    def titulo(self):
        return self._titulo

    @titulo.setter
    def titulo(self, valor):
        if not valor:
            raise ValueError("El título no puede estar vacío.")
        self._titulo = valor

    def escribir_pelicula(self):
        return f'{self.id_pelicula},{self.titulo}'
