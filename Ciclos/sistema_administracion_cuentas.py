# Sistema de administración de cuentas usando ciclo while
print("\n **** Sistema de Administración de Cuentas... ****")

salir = False  # Variable para controlar la salida del sistema

while not salir:
    print('''\nMenú de opciones:
    1. Crear cuenta
    2. Eliminar cuenta    
    3. Salir''')
    
    opcion = int(input("Seleccione una opción (1-3): "))

    if opcion == 1:
        print(f"Creando una nueva cuenta...")
    elif opcion == 2:
        print(f"Eliminando una cuenta...")
    elif opcion == 3:
        print("Saliendo del sistema de administración de cuentas.")
        salir = True    
    else:
        print("Opción no válida. Por favor, seleccione una opción del 1 al 3.")
        
# Fin del sistema de administración de cuentas