# Ejercicio de creación de una calculadora simple usando ciclo while y sentencias condicionales

print("\n **** Calculadora Simple en Python ****")
resultado = 0
salir = False  # Variable para controlar la salida de la calculadora

while not salir:
    print('''\nMenú de operaciones:
    1. Sumar
    2. Restar    
    3. Multiplicar
    4. Dividir
    5. Salir''')
    
    opcion = int(input("Seleccione una operación (1-5): "))

    if opcion >= 1 and opcion <= 4:
        num1 = float(input("Ingrese el primer número: "))
        num2 = float(input("Ingrese el segundo número: "))

        if opcion == 1:
            resultado = num1 + num2
            print(f"El resultado de la suma es: {resultado}")
        elif opcion == 2:
            resultado = num1 - num2
            print(f"El resultado de la resta es: {resultado}")
        elif opcion == 3:
            resultado = num1 * num2
            print(f"El resultado de la multiplicación es: {resultado}")
        elif opcion == 4:
            if num2 != 0:
                resultado = num1 / num2
                print(f"El resultado de la división es: {resultado}")
            else:
                print("Error: No se puede dividir por cero.")
    elif opcion == 5:
        print("Saliendo de la calculadora. ¡Hasta pronto!")
        salir = True   
    else:
        print("Opción no válida. Por favor, seleccione una opción del 1 al 5.")