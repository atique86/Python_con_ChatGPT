class Persona():
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    # Sobreescribiendo el método __str__
    def __str__(self):
        return f"Persona (nombre: {self.nombre}, edad: {self.edad})"
    
# Programa principal
print("\nDemostración de la clase Object en Python")
if __name__ == "__main__":
    persona1 = Persona("Ana", 28)
    print(persona1)  # Llama al método __str__ sobrescrito
