class Snack:
    contador_snacks = 0
    
    def __init__(self, nombre='', precio=0.0):
        Snack.contador_snacks += 1
        self._id_snack = Snack.contador_snacks
        self._nombre = nombre
        self._precio = precio
        
    def __str__(self):
        return f'Snack [ID: {self._id_snack}, Nombre: {self._nombre}, Precio: ${self._precio:.2f}]'
    
    # 🔐 Getters
    @property
    def id_snack(self):
        return self._id_snack

    @property
    def nombre(self):
        return self._nombre

    @property
    def precio(self):
        return self._precio

    # 🔧 Setters con validación
    @nombre.setter
    def nombre(self, valor):
        if not valor:
            raise ValueError("El nombre no puede estar vacío")
        self._nombre = valor

    @precio.setter
    def precio(self, valor):
        if valor < 0:
            raise ValueError("El precio no puede ser negativo")
        self._precio = valor
    
    def escribir_snack(self):
        return f'{self._id_snack},{self._nombre},{self._precio:.2f}'
    