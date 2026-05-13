class Animal:
    def comer(self):
        return "El animal está comiendo."
    
    def dormir(self):
        return "El animal está durmiendo."
    
    
class Perro(Animal):
    def ladrar(self):
        return "El perro está ladrando."
    
    # Sobrescribiendo el método dormir
    def dormir(self):
        return "El perro duerme 15 horas al día."

# Programa principal
print("Demostración de Herencia en Python")
if __name__ == "__main__":
    print("Creando un objeto de la clase padre - Animal:")
    animal1 = Animal()
    print(animal1.comer())
    print(animal1.dormir())
    
    print("\nCreando un objeto de la clase hija - Perro:")
    mi_perro = Perro()
    print(mi_perro.comer())   # Heredado de Animal
    print(mi_perro.dormir())  # Heredado de Animal sobrescrito en Perro
    print(mi_perro.ladrar())  # Método específico de Perro