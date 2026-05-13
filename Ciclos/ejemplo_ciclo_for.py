print('\n **** Repetición de un mensaje usando ciclo for... **** ')

mensaje = input("Ingrese el mensaje que desea repetir: ")
repeticiones = int(input("Ingrese la cantidad de repeticiones: "))

for i in range(repeticiones - 1):
    print(f"{i + 1}: {mensaje}")
    
# Fin del programa de repetición de mensaje