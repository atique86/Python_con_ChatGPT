# Programa: Receta de cocina
# Descripción: Solicita al usuario los datos principales de una receta y los muestra en pantalla.

# 🧾 Captura de valores
nombre_receta = input("Ingrese el nombre de la receta: ").strip()
ingredientes = input("Ingrese los ingredientes (separados por comas): ").strip()
tiempo_preparacion = int(input("Ingrese el tiempo de preparación (en minutos): "))
dificultad = input("Ingrese la dificultad (Alta, Media o Baja): ").capitalize().strip()

# 📋 Mostrar los resultados
print("\n**** Receta de cocina ****")
print(f"""
🍽️ Nombre de la receta: {nombre_receta}
🧂 Ingredientes: {ingredientes}
⏱️ Tiempo de preparación: {tiempo_preparacion} minutos
🔥 Dificultad: {dificultad}
""")
