# Sistema de tienda en linea para determinar descuentos a partir de monto de compra y membresía
print('\n **** Sistema de tienda en línea **** ')

# Monto minimo de compra para aplicar descuento
MONTO_MINIMO = 1000

# Solicitar al usuario que ingrese el monto de su compra
monto_compra = float(input('Ingrese el monto de su compra: '))
# Solicitar al usuario que indique si es miembro (Si/No)
es_miembro = input('¿Es usted miembro? (Si/No): ').strip().lower()

# Determinar si se aplica descuento
if monto_compra >= MONTO_MINIMO and es_miembro == 'si':
    descuento = monto_compra * 0.10  # 10% de descuento
    porcentaje_descuento = 10 
elif es_miembro == 'si':
    descuento = monto_compra * 0.05  # 5% de descuento
    porcentaje_descuento = 5
else:
    descuento = 0  # No hay descuento    
    
# Calcular monto final después del descuento
monto_final = monto_compra - descuento

# Mostrar el monto final al usuario

if descuento > 0:
    print(f'''
    **** Resumen de compra ****
    Monto de compra: ${monto_compra:.2f}
    Es miembro: {es_miembro.capitalize()}
    Descuento aplicado ({porcentaje_descuento}%): ${descuento:.2f}
    El monto final después del descuento es: ${monto_final:.2f}
    ''')
else:
    print(f'''
    **** Resumen de compra ****
    Monto de compra: ${monto_compra:.2f}
    Es miembro: {es_miembro.capitalize()}
    No se aplicó ningún descuento. Lo invitamos a hacerse miembro para obtener descuentos.
    El monto final es: ${monto_final:.2f}
    ''')
    