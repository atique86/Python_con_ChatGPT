from dispositivo_entrada import DispositivoEntrada


class Teclado(DispositivoEntrada):
    contador_teclados = 0

    # Constructor de la clase Teclado
    def __init__(self, marca, tipo_entrada):
        Teclado.contador_teclados += 1
        self.id_teclado = Teclado.contador_teclados        
        super().__init__(marca, tipo_entrada)
        
    def __str__(self):
        return f"Teclado [ID: {self.id_teclado}, Marca: {self.marca}, Tipo de Entrada: {self.tipo_entrada}]"
    
# Código de prueba
if __name__ == "__main__":
    teclado1 = Teclado("Logitech", "USB")
    print(teclado1)
    
    teclado2 = Teclado("Microsoft", "Bluetooth")
    print(teclado2)
