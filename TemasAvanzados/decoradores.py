# Programa: Ejemplo de decoradores en Python
# Descripción: Este programa demuestra cómo crear y usar decoradores en Python.

print("\n**** Ejemplo de decoradores en Python ****")

# Definición de un decorador simple
def decorador(funcion):
    def wrapper(*args, **kwargs):
        print("Antes de llamar a la función.")
        resultado = funcion(*args, **kwargs)
        print("Después de llamar a la función.")
        return resultado
    return wrapper

@decorador
def saludar(nombre):
    print(f"Hola, {nombre}!")
    
# Uso del decorador
saludar("Mundo")
