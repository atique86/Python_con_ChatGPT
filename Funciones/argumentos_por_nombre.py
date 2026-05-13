print(' ***** Función con argumentis por nombre ***** ')

def crear_persona(nombre, edad = 0, ciudad = ''): # Tiene dos argunentos por defecto
    print(f'Nombre: {nombre}, Edad: {edad}, Ciudad: {ciudad}')
    
# Llamadas a la función con argumentos por nombre
crear_persona('Carlos', 30, 'Madrid')
crear_persona(edad=25, ciudad='Barcelona', nombre='Lucía')
crear_persona(nombre = 'Ana')
crear_persona('Ricardo')
    