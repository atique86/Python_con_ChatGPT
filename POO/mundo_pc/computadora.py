from monitor import Monitor
from raton import Raton
from teclado import Teclado


class Computadora:
    contador_computadoras = 0  # Atributo de clase para contar instancias
    
    # Constructor de la clase Computadora
    def __init__(self, nombre, monitor, teclado, raton):
        Computadora.contador_computadoras += 1
        self.id_computadora = Computadora.contador_computadoras
        self.nombre = nombre
        self.monitor = monitor
        self.teclado = teclado
        self.raton = raton

    # Método para representar el objeto como una cadena
    def __str__(self):
        return (f'''Computadora: {self.nombre} ({self.id_computadora})
        {self.monitor}
        {self.teclado}
        {self.raton}''')
        
# Código de prueba
if __name__ == "__main__":    

    monitor1 = Monitor("Dell", 24)
    teclado1 = Teclado("Logitech", "USB")
    raton1 = Raton("Microsoft", "Bluetooth")
    
    computadora1 = Computadora("HP", monitor1, teclado1, raton1)
    print(computadora1)
    
    monitor2 = Monitor("Samsung", 27)
    teclado2 = Teclado("HP", "USB")
    raton2 = Raton("Logitech", "USB")
    
    computadora2 = Computadora("Asus", monitor2, teclado2, raton2)
    print(computadora2)