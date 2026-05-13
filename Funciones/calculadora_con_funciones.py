# Ejercicio para crear una calculadora simple con funciones en Python
# La calculadora debe permitir al usuario realizar operaciones básicas como suma, resta, multiplicación y división.
# Debe tener un menú para seleccionar la operación deseada y solicitar los números al usuario.

def mostrar_menu():
    print("""\n**** Calculadora Simple con Funciones ****    
    1. Sumar
    2. Restar
    3. Multiplicar
    4. Dividir
    5. Salir""")
    opcion = input("Seleccione una opción (1-5): ")
    return opcion

def pedir_numeros():
    num1 = float(input("Ingrese el primer número: "))
    num2 = float(input("Ingrese el segundo número: "))
    return num1, num2

def sumar(a, b):
    return a + b

def restar(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    if b != 0:
        return a / b
    else:
        return "Error: División por cero no permitida."
    
def main():
    while True:
        opcion = mostrar_menu()
        if opcion in ['1', '2', '3', '4']:
            num1, num2 = pedir_numeros()
            
            if opcion == '1':
                resultado = sumar(num1, num2)
                print(f"Resultado: {num1} + {num2} = {resultado}")
            elif opcion == '2':
                resultado = restar(num1, num2)
                print(f"Resultado: {num1} - {num2} = {resultado}")
            elif opcion == '3':
                resultado = multiplicar(num1, num2)
                print(f"Resultado: {num1} * {num2} = {resultado}")
            elif opcion == '4':
                resultado = dividir(num1, num2)
                print(f"Resultado: {num1} / {num2} = {resultado:.2f}")
        elif opcion == '5':
            print("Gracias por usar la calculadora. ¡Hasta luego!")
            break
        else:
            print("Opción no válida. Por favor, seleccione una opción del 1 al 5.")
            
if __name__ == '__main__':
    main()
