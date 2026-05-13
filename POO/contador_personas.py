class Persona:
    # Atributo de clase
    contador_personas = 0
    
    def __init__(self, nombre, apellido):
        # Incrementar el contador de personas cada vez que se crea un nuevo objeto
        Persona.contador_personas += 1
        self.id_persona = Persona.contador_personas  # ID único para cada persona
        self.nombre = nombre
        self.apellido = apellido
        
        
    def mostrar_persona(self):
        print(f'''Persona ID: {self.id_persona}
        Nombre: {self.nombre}
        Apellido: {self.apellido}''')
        
    @staticmethod
    def get_contador_personas_estatico():
        print('Metodo estatico')
        return Persona.contador_personas
    
    @classmethod
    def get_contador_personas_clase(cls):
        print('Metodo de clase')
        return cls.contador_personas
        
# Programa Principal
if __name__ == "__main__":
    persona1 = Persona('Ana', 'García')
    persona1.mostrar_persona()
    
    persona2 = Persona('Luis', 'Martínez')
    persona2.mostrar_persona()
    
    persona3 = Persona('Sofía', 'Rodríguez')
    persona3.mostrar_persona()
    
    # Imprimir el valor del atributo de clase contador_personas
    print(f'Total de personas creadas: {Persona.contador_personas}')
    print(f'Total de personas creadas (método estático): {Persona.get_contador_personas_estatico()}')
    print(f'Total de personas creadas (método de clase): {Persona.get_contador_personas_clase()}')
        