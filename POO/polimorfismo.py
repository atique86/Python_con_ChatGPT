class Animal:
    def hacer_sonido(self):
        return "El animal hace un sonido genérico."
    
class Gato(Animal):
    def hacer_sonido(self):
        return "El gato maúlla."
    
class Vaca(Animal):
    def hacer_sonido(self):
        return "La vaca muge."

class Cerdo(Animal):
    def hacer_sonido(self):
        return "El cerdo gruñe."
    
# Programa principal
print("\nDemostración de Polimorfismo en Python")
if __name__ == "__main__":
    print("Creando un objeto de la clase padre - Animal:")
    animal1 = Animal()
    print(animal1.hacer_sonido())
    
    print("\nCreando objetos de las clases hijas - Gato, Vaca, Cerdo:")
    gato = Gato()
    vaca = Vaca()
    cerdo = Cerdo()
    print(gato.hacer_sonido())  # Método sobrescrito en Gato
    print(vaca.hacer_sonido())  # Método sobrescrito en Vaca
    print(cerdo.hacer_sonido())  # Método sobrescrito en Cerdo
