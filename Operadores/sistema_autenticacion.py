# Sistema de autenticación

# Sistema que valida el usuario y la contraseña
print('\n **** Sistema de Autenticación **** ')

# Credenciales predefinidas (para fines de demostración)
USUARIO_CORRECTO = 'admin'
CONTRASENA_CORRECTA = '1234'

# Solicitar al usuario que ingrese sus credenciales
usuario_ingresado = input('Ingrese su usuario: ')
contrasena_ingresada = input('Ingrese su contraseña: ')

# Validar las credenciales usando operadores lógicos
validacion_exitosa = (usuario_ingresado == USUARIO_CORRECTO) and (contrasena_ingresada == CONTRASENA_CORRECTA)
print('Validación exitosa?: ', validacion_exitosa)