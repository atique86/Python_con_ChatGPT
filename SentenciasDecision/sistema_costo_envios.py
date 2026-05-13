# Sistema para determinar el costo de envíos según el peso del paquete y destino (nacional o internacional)
print('\n **** Sistema de costo de envíos **** ')

# Solicitar al usuario que ingrese el peso del paquete
peso = float(input('Ingrese el peso del paquete en kg: '))
# Solicitar al usuario que ingrese el destino del envío
destino = input('Ingrese el destino del envío (Nacional/Internacional): ').strip().lower()

# Definir costos base y adicionales
COSTO_BASE_NACIONAL = 10  # Costo base para envíos nacionales
COSTO_BASE_INTERNACIONAL = 20  # Costo base para envíos internacionales

# Determinar el costo del envío según el peso y destino
if destino == 'nacional':
    costo_envio = COSTO_BASE_NACIONAL * peso
elif destino == 'internacional':
    costo_envio = COSTO_BASE_INTERNACIONAL * peso
else:
    costo_envio = 0  # Destino inválido
    
# Mostrar el costo del envío al usuario
if costo_envio > 0:
    print(f'El costo de envío para un paquete de {peso} kg con destino {destino.capitalize()} es: ${costo_envio:.2f}')  
else:
    print('Destino inválido. Por favor, ingrese "Nacional" o "Internacional".')
