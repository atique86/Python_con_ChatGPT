# Crear clase Aritmetica
class Aritmetica:
    # Método constructor
    def __init__(self, operando1=0, operando2=0):
        self._operando1 = operando1
        self._operando2 = operando2

    # Método para sumar
    def sumar(self):
        return self._operando1 + self._operando2

    # Método para restar
    def restar(self):
        return self._operando1 - self._operando2

    # Método para multiplicar
    def multiplicar(self):
        return self._operando1 * self._operando2

    # Método para dividir - MEJORADO: Maneja números decimales
    def dividir(self):
        if self._operando2 != 0:
            return self._operando1 / self._operando2
        else:
            return "Error: División por cero"
    
    # NUEVO: Método para potencia
    def potencia(self):
        return self._operando1 ** self._operando2
    
    # NUEVO: Método para módulo (resto de división)
    def modulo(self):
        if self._operando2 != 0:
            return self._operando1 % self._operando2
        else:
            return "Error: No se puede calcular módulo por cero"
        
    # Metodos getters y setters - MEJORADOS: Con validación básica
    def get_operando1(self):
        return self._operando1
    
    def set_operando1(self, operando1):
        # Validación simple
        if isinstance(operando1, (int, float)):
            self._operando1 = operando1
        else:
            print("Error: operando1 debe ser un número")
        
    def get_operando2(self):
        return self._operando2
    
    def set_operando2(self, operando2):
        # Validación simple
        if isinstance(operando2, (int, float)):
            self._operando2 = operando2
        else:
            print("Error: operando2 debe ser un número")
    
    # NUEVO: Método para mostrar información del objeto
    def mostrar_operandos(self):
        return f"Operando 1: {self._operando1}, Operando 2: {self._operando2}"
    
    # NUEVO: Método para obtener todos los resultados
    def obtener_todos_resultados(self):
        resultados = {
            'Suma': self.sumar(),
            'Resta': self.restar(),
            'Multiplicación': self.multiplicar(),
            'División': self.dividir(),
            'Potencia': self.potencia(),
            'Módulo': self.modulo()
        }
        return resultados


# Creación de Objetos - MEJORADO: Más organizado y educativo
if __name__ == "__main__":
    print("=" * 50)
    print("       CALCULADORA ARITMÉTICA - DEMOSTRACIÓN")
    print("=" * 50)
    
    # Crear un objeto de la clase Aritmetica
    aritmetica1 = Aritmetica(5, 7) 
    print('\n🧮 Objeto 1 de la clase Aritmetica')
    print('-' * 40)
    print(f'Operando 1: {aritmetica1.get_operando1()}, Operando 2: {aritmetica1.get_operando2()}')
    print("Suma:", aritmetica1.sumar())
    print("Resta:", aritmetica1.restar())
    print("Multiplicación:", aritmetica1.multiplicar())
    print("División:", aritmetica1.dividir())
    print("Potencia:", aritmetica1.potencia())  # NUEVO
    print("Módulo:", aritmetica1.modulo())      # NUEVO
    
    # Crear otro objeto de la clase Aritmetica
    aritmetica2 = Aritmetica(12, 16)
    print('\n🧮 Objeto 2 de la clase Aritmetica')
    print('-' * 40)
    print(f'Operando 1: {aritmetica2.get_operando1()}, Operando 2: {aritmetica2.get_operando2()}')
    print("Suma:", aritmetica2.sumar())
    print("Resta:", aritmetica2.restar())
    print("Multiplicación:", aritmetica2.multiplicar())
    print("División:", aritmetica2.dividir())
    
    # Modificar los operandos
    aritmetica2.set_operando1(20)
    aritmetica2.set_operando2(4)
    print('\n✏️  Después de modificar los operandos del objeto 2')
    print('-' * 50)
    print(f'Operando 1: {aritmetica2.get_operando1()}, Operando 2: {aritmetica2.get_operando2()}')
    print("Suma:", aritmetica2.sumar())
    print("Resta:", aritmetica2.restar())
    print("Multiplicación:", aritmetica2.multiplicar())
    print("División:", aritmetica2.dividir())
    print("Potencia:", aritmetica2.potencia())
    print("Módulo:", aritmetica2.modulo())
    
    # NUEVO: Demostración de división por cero
    print('\n⚠️  Demostración de manejo de errores')
    print('-' * 40)
    aritmetica3 = Aritmetica(10, 0)
    print(f'Operandos: {aritmetica3.mostrar_operandos()}')
    print("División por cero:", aritmetica3.dividir())
    print("Módulo por cero:", aritmetica3.modulo())
    
    # NUEVO: Demostración del método obtener_todos_resultados
    print('\n📊 Todos los resultados del objeto 2')
    print('-' * 35)
    resultados = aritmetica2.obtener_todos_resultados()
    for operacion, resultado in resultados.items():
        print(f"{operacion}: {resultado}")
    
    print("\n" + "=" * 50)
    print("           DEMOSTRACIÓN COMPLETADA")
    print("=" * 50)