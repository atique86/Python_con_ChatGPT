print(' *** Obtener Coordenadas **** ')

def obtener_coordenadas():
    x, y, z = 10, 20, 30
    #return (x, y, z) # No hay necesidad de usar parentesis para definir una tupla
    return x, y, z

# Llamar la función
resultado = obtener_coordenadas()
print(resultado)

# Unpacking de la tupla
x1, y1, z1 = resultado

# Imprimir los valores de manera individual
print(f'coordenada x = {x1}, coordenada y = {y1}, coordenada z = {z1}')
