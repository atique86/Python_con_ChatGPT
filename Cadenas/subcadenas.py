# Programa: Ejemplo de uso de subcadenas

correo = 'marcela@micorreo.com'
indice_arroba = correo.index('@')
print(f'Valor del indice del caracter arroba: {indice_arroba}')
usuario = correo[:indice_arroba]
print(f'Usuario extraído del correo: {usuario}')
dominio = correo[indice_arroba + 1:correo.index('.')]
print(f'Dominio extraído del correo: {dominio}')

# Busqueda de subcadenas
print('\n--- Búsqueda de subcadenas ---')
frase = 'Python es un lenguaje de programación. Python es popular.'
contador_python = frase.count('Python')
print(f'La palabra "Python" aparece {contador_python} veces en la frase.')
posicion_programacion = frase.find('programación')
print(f'La palabra "programación" comienza en el índice: {posicion_programacion}')
subcadena_no_encontrada = frase.find('Java')
print(f'Intento de búsqueda de "Java": {subcadena_no_encontrada} (indica que no se encontró)')

# Reemplazo de subcadenas
print('\n--- Reemplazo de subcadenas ---')
nueva_frase = frase.replace('Python', 'Java')
print(f'Frase original: {frase}')
print(f'Frase modificada: {nueva_frase}')

# Multiplicación de subcadenas
print('\n--- Multiplicación de subcadenas ---')
subcadena = 'Hola'
multiplicada = subcadena * 3
print(f'Subcadena original: {subcadena}')
print(f'Subcadena multiplicada: {multiplicada}')