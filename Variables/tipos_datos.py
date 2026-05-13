# Ejemplo de tipos de datos en Python

print(" **** Ejemplo de tipos de datos en Python ****")

# 🔢 1. Números
entero = 10            # int
decimal = 3.14         # float
complejo = 2 + 3j      # complex

print("Entero:", entero)
print("Decimal:", decimal)
print("Complejo:", complejo)

# 🧵 2. Cadenas de texto (str)
nombre = "Andrés"
mensaje = 'Aprendiendo Python'
print("\nNombre:", nombre)
print("Mensaje:", mensaje)

# ✅ 3. Booleanos
es_estudiante = True
tiene_experiencia = False
print("\n¿Es estudiante?", es_estudiante)
print("¿Tiene experiencia?", tiene_experiencia)

# 📋 4. Listas (list)
frutas = ["manzana", "pera", "uva"]
print("\nLista de frutas:", frutas)
print("Primera fruta:", frutas[0])  # acceso por índice

# 🧱 5. Tuplas (tuple)
coordenadas = (10, 20)
print("\nTupla de coordenadas:", coordenadas)

# 🧭 6. Conjuntos (set)
colores = {"rojo", "azul", "verde", "rojo"}  # "rojo" se repite pero el set lo elimina
print("\nConjunto de colores:", colores)

# 📚 7. Diccionarios (dict)
persona = {
    "nombre": "Andrés",
    "edad": 25,
    "profesion": "Ingeniero"
}
print("\nDiccionario persona:", persona)
print("Nombre de la persona:", persona["nombre"])

# 🪶 8. Valor None
variable_vacia = None
print("\nValor None:", variable_vacia)
