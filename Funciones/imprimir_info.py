print(' **** Uso de kwargs para imprimir información ****')

# Función que acepta argumentos variables de tipo clave-valor
def imprimir_info(**kwargs):
    print('Valores recibidos:')
    for llave, valor in kwargs.items():
        print(f'{llave}:{valor}')
        
# Llamar la función con diferentes pares clave-valor
imprimir_info(nombre='Ana', edad=28, ciudad='Madrid', profesion='Ingeniera')
imprimir_info(nombre='Luis', edad=35, pais='México')