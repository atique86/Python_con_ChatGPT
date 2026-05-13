# Sistema de autenticación de usuarios
print('\n **** Sistema de autenticación **** ')

# Credenciales predefinidas
USUARIO_VALIDO = 'admin'
CONTRASENA_VALIDA = '1234'

# Solicitar al usuario que ingrese sus credenciales
usuario_ingresado = input('Ingrese su nombre de usuario: ')
contrasena_ingresada = input('Ingrese su contraseña: ')

# Verificar las credenciales
if usuario_ingresado == USUARIO_VALIDO and contrasena_ingresada == CONTRASENA_VALIDA:
    print('¡Bienvenido al Sistema!')
elif usuario_ingresado == USUARIO_VALIDO:
    print('Contraseña incorrecta.')
elif contrasena_ingresada == CONTRASENA_VALIDA:
    print('Usuario incorrecto.')
else:
    print('Usuario y contraseña incorrectos.')
# Fin del sistema de autenticación
