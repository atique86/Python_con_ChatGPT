print(' **** Función Par **** ')

# Función para saber su un número es par
def es_par(numero):
    if numero % 2 == 0:
        return True
    else:
        return False
    
# Probar la función con diferentes números
if __name__ == '__main__':
    numero = int(input('Ingrese un número para verificar si es par: '))
    if es_par(numero):
        print(f'El número {numero} es par.')
    else:
        print(f'El número {numero} no es par.')
        