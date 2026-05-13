# Sistema de generación de ticket de venta
print('\n **** Generación de Ticket de Venta **** ')
# Datos del producto
precio_leche = float(input('Ingrese el precio de la leche: '))
precio_pan = float(input('Ingrese el precio del pan: '))
precio_lechuga = float(input('Ingrese el precio de la lechuga: '))
precio_platano = float(input('Ingrese el precio del plátano: '))
descuento_porcentaje = int(input('Ingrese el porcentaje de descuento a aplicar (%): '))

# Calcular el subtotal (sin impuestos)
subtotal = precio_leche + precio_pan + precio_lechuga + precio_platano

# Calcular el descuento
descuento = subtotal * (descuento_porcentaje / 100)

# Subtotal con descuento aplicado
subtotal_con_descuento = subtotal - descuento

# Calcular el impuesto (IVA 16%)
impuesto = subtotal_con_descuento * 0.16

# Calcular el total a pagar
costo_total = subtotal_con_descuento + impuesto

# Generar el ticket de venta
print(f'''\n **** TICKET DE VENTA **** 
Subtotal: ${subtotal:.2f}
Descuento ({descuento_porcentaje}%): -${descuento:.2f}
Subtotal con descuento: ${subtotal_con_descuento:.2f}
Impuesto (IVA 16%): ${impuesto:.2f}
Total a pagar: ${costo_total:.2f}''')
