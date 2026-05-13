# Sistema de descuentos VIP
print(" **** Bienvenido al sistema de descuentos VIP ****")

# Definir constantes
NO_PRODUCTOS_COMPRADOS = 10

# Capturar datos
cantidad_productos = int(input("\nIngrese la cantidad de productos comprados: "))
tiene_membresia = input('Tiene la membresia VIP? (Si/No): ')

es_elegible_descuento = (cantidad_productos >= NO_PRODUCTOS_COMPRADOS) and (tiene_membresia.lower() == 'si')

print(f'¿Tiene acceso al descuento?: {es_elegible_descuento}')