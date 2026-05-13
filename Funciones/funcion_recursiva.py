print(' **** Imprimir del 1 al 5 de forma recursiva **** ')

# Definir la función recursiva
def función_recursiva(numero):
    # Caso base
    if numero == 1:
        print(numero, end = ' ')
    else:
        función_recursiva(numero-1)
        print(numero, end = ' ')

# Llamar la función con el valor inicial
if __name__ == '__main__':
    función_recursiva(5)
