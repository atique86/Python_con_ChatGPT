print(' **** Bienvenido al sistema bancario **** ')

salir_sistema = input('¿Desea salir del sistema bancario? (Si/No): ').strip().lower()

if not salir_sistema == 'si':
    print('Continuamos en el sistema bancario.')
else:
    print('Saliendo del sistema bancario. ¡Hasta luego!')