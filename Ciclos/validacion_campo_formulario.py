print('\n **** Validación de Campo de Formulario... **** ')

nombre_usuario = None

while not nombre_usuario:
    nombre_usuario = input("Ingrese su nombre de usuario: ")
    if not nombre_usuario:
        print("El nombre de usuario no puede estar vacío. Por favor, inténtelo de nuevo.")
    else:
        print(f"¡Bienvenido, {nombre_usuario}!")
        
# Fin del programa de validación de campo de formulario
        