class Monitor:
    contador_monitores = 0
    # Constructor de la clase Monitor
    def __init__(self, marca, tamanio):
        Monitor.contador_monitores += 1
        self.id_monitor = Monitor.contador_monitores
        self.marca = marca
        self.tamanio = tamanio
        
    def __str__(self):
        return f"Monitor [ID: {self.id_monitor}, Marca: {self.marca}, Tamaño: {self.tamanio} pulgadas]"
    
# Código de prueba
if __name__ == "__main__":
    monitor1 = Monitor("Dell", 24)
    print(monitor1)
    
    monitor2 = Monitor("Samsung", 27)
    print(monitor2)
        