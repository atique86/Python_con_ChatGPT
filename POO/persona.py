# Definir la clase Persona
class Persona:
    
    # Constructor de la clase __init__ (dunder - double underscore)
    def __init__(self, nombre, apellido):
       # Crear los atributos de la clase
        self.nombre = nombre
        self.apellido = apellido        
    
        
    def mostrar_persona(self):
        print(f'''Persona:
        Nombre: {self.nombre}
        Apellido: {self.apellido}''')
        
        
# Creación de Objetos
if __name__ == "__main__":
    # Creación del primer objeto Persona
    persona1 = Persona('Juan', 'Pérez')
    #persona1.inicializar_persona("Juan", "Pérez")
    persona1.mostrar_persona()
    
    persona2 = Persona('Pablo', 'López')
    #persona2.inicializar_persona("María", "Gómez")
    persona2.mostrar_persona()
    print(persona2)
    print(id(persona2))
    print(hex(id(persona2)))
        