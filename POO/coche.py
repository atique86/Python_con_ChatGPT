# Definir la clase Coche
class Coche:
    
    # Constructor de la clase __init__ (dunder - double underscore)
    def __init__(self, marca, modelo, color):
       # Crear los atributos de la clase
        #self.marca = marca # Atributo publico
        self._marca = marca 
        self._modelo = modelo # Atributo protegido
        #self.__color = color # Atributo privado
        self._color = color
        
    def conducir(self):
        print(f'''Conduciendo el coche:
        Marca: {self._marca}
        Modelo: {self._modelo}
        Color: {self._color}''')
        
    def get_marca(self):
        return self._marca
    
    def set_marca(self, marca):
        self._marca = marca
        
    def get_modelo(self):
        return self._modelo
    
    def set_modelo(self, modelo):
        self._modelo = modelo
        
    def get_color(self):
        return self._color
    
    def set_color(self, color):
        self._color = color         
    
        
# Programa Principal
if __name__ == "__main__":
    # Creación del primer objeto Coche
    coche1 = Coche('Toyota', 'Corolla', 'Rojo')
    coche1.__color = 'Verde'  # No se puede modificar directamente, esto es una mala práctica
    coche1.conducir()
    
    # Utlilizando el concepto de encapsulamiento
    coche1.set_marca('Honda')
    coche1.set_modelo('Civic')
    coche1.set_color('Azul')
    coche1.conducir()
    print(f'Atributos del coche: {coche1.__dict__}')
        
    