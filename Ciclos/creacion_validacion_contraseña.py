# Programa para solicitar la validación al momento de crear una contraseña
print("\n **** Creación y Validación de Contraseña... ****")

# Constante de longitud mínima de la contraseña
LONGITUD_MINIMA = 6
contador = 0

# Solicitar al usuario el nombre de usuario
nombre_usuario = input("Ingrese su nombre de usuario: ")


# Validación de la contraseña
contraseña_valida = False  # Variable para controlar la validez de la contraseña

while not contraseña_valida:
    # Solicitar al usuario la creación de una contraseña
    contraseña = input("Cree una contraseña: ")
    # Resetear el contador para cada intento
    contador = 0
    
    # Contar la longitud de la contraseña
    for caracter in contraseña:
        contador += 1
    if contador > LONGITUD_MINIMA:
        contraseña_valida = True
        print("Contraseña valida.")
    else:
        print(f"Contraseña inválida. La contraseña debe tener al menos {LONGITUD_MINIMA} caracteres.") 
    
# Fin del programa de creación y validación de contraseña

