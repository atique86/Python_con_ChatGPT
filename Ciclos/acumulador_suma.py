# Programara para realizar la suma acumulada de números ingresados por el usuario
print("\n **** Acumulador de Suma... ****")

acumulador = 0  # Variable para almacenar la suma acumulada
contador = 1  # Contador para el número de entradas
cantidad_numeros = int(input("Ingrese el número maximo de números a sumar: "))

while contador <= cantidad_numeros:
    print(f'\nacumulador + número -> {acumulador} + {contador} ')
    acumulador += contador  # Sumar el número al acumulador
    contador += 1  # Incrementar el contador
    print(f"Suma acumulada hasta ahora: {acumulador}") 
print(f"La suma total de los {cantidad_numeros} primeros números es: {acumulador}")

# Fin del programa
