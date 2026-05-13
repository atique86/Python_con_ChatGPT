# Programa para realizar el calculo del promedio de calificaciones
print("\n**** Programa para calcular el promedio de calificaciones ****")

# Crear una lista para almacenar las calificaciones
calificaciones = []

# Solicitar al usuario el número de calificaciones a ingresar
num_calificaciones = int(input("\n¿Cuántas calificaciones desea ingresar?: "))

# Ingresar las calificaciones
for i in range(num_calificaciones):
    calificacion = float(input(f"Ingrese la calificación [{i + 1}]: "))
    calificaciones.append(calificacion)
    
# Mostrar las calificaciones ingresadas
print("\nCalificaciones ingresadas:", calificaciones)

    
# Calcular el promedio de las calificaciones
suma_calificaciones = sum(calificaciones)
promedio = suma_calificaciones / num_calificaciones if num_calificaciones > 0 else 0
print(f"\nEl promedio de las calificaciones es: {promedio:.2f}")

# Fin del programa
