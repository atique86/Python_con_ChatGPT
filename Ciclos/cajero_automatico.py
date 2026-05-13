# Ejercicio de ejemplo simulando un cajero automático usando ciclo while y sentencias condicionales
print("\n **** Cajero Automático... ****")
SALDO_INICIAL = 1000
saldo = SALDO_INICIAL
salir = False  # Variable para controlar la salida del cajero automático

while not salir:
    print(f'''\nMenú de opciones:
    1. Consultar saldo
    2. Retirar dinero    
    3. Depositar dinero
    4. Salir''')
    
    opcion = int(input("Seleccione una opción (1-4): "))

    if opcion == 1:
        print(f"Su saldo actual es: ${saldo}")
    elif opcion == 2:
        monto_retiro = float(input("Ingrese el monto a retirar: $"))
        if monto_retiro > saldo:
            print("Fondos insuficientes para realizar el retiro.")
        else:
            saldo -= monto_retiro
            print(f"Ha retirado: ${monto_retiro}. Su nuevo saldo es: ${saldo}")
    elif opcion == 3:
        monto_deposito = float(input("Ingrese el monto a depositar: $"))
        saldo += monto_deposito
        print(f"Ha depositado: ${monto_deposito}. Su nuevo saldo es: ${saldo}")
    elif opcion == 4:
        print("Saliendo del cajero automático. ¡Gracias por usar nuestros servicios!")
        salir = True   
    else:
        print("Opción no válida. Por favor, seleccione una opción del 1 al 4.")
