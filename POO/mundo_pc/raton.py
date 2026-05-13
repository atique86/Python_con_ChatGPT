from dispositivo_entrada import DispositivoEntrada


class Raton(DispositivoEntrada):
    contador_ratones = 0

    # Constructor de la clase Raton
    def __init__(self, marca, tipo_entrada):
        Raton.contador_ratones += 1
        self.id_raton = Raton.contador_ratones
        # self.marca = marca
        # self.tipo_entrada = tipo_entrada
        super().__init__(marca, tipo_entrada)
        
    def __str__(self):
        return f"Raton [ID: {self.id_raton}, Marca: {self.marca}, Tipo de Entrada: {self.tipo_entrada}]"
    
# Código de prueba
if __name__ == "__main__":
    raton1 = Raton("Logitech", "USB")
    print(raton1)
    
    raton2 = Raton("Microsoft", "Bluetooth")
    print(raton2)
