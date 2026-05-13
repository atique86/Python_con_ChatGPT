from random import randint

# Ejercicio de Python para adivinar un número aleatorio.
# El programa genera un número aleatorio entre 1 y 100, y el usuario debe adivinarlo.
# Limitar la cantidad de intentos y proporcionar pistas si el número es mayor o menor.

# Crear variable del número aleatorio
numero_aleatorio = randint(1, 50)

# Contador de intentos
intentos = 0

# Mensaje de bienvenida
print("\n **** ¡Bienvenido al juego de adivinar el número! **** ")
print("He seleccionado un número entre 1 y 50. ¿Puedes adivinar cuál es?")
adivinado = False

while not adivinado:
    # Solicitar al usuario que ingrese un número
    intento = input("\nIngresa tu número: ")
    
    # Validar que la entrada sea un número
    if not intento.isdigit():
        print("Por favor, ingresa un número válido.")
        continue
    
    intento = int(intento)
    intentos += 1
    
    if intentos < 10:
        #print(f"Tienes {10 - intentos} intentos restantes.")
        # Verificar si el número es correcto
        if intento < numero_aleatorio:
            print("Demasiado bajo. Intenta de nuevo.")
        elif intento > numero_aleatorio:
            print("Demasiado alto. Intenta de nuevo.")
        else:
            adivinado = True
            print(f"¡Felicidades! Has adivinado el número {numero_aleatorio} en {intentos} intentos.")
    else:
        print(f"Lo siento, has excedido el número máximo de intentos. El número era {numero_aleatorio}.")
        break   
        
# Fin del programa de adivinar el número
