# Sistema de prestamo de libros
print(' **** Sistema de Prestamo de Libros')

DISTANCIA_PERMITIDA = 3
tiene_credencial = input('Tiene credencial de estudiante (Si/No)?: ')
distancia_bibloteca_km = int(input('A cuantos kilometros vive de la biblioteca?: '))

es_elegible_prestamo = (tiene_credencial.lower() == 'si' or distancia_bibloteca_km <= DISTANCIA_PERMITIDA)
print(f'¿Usted es elegible para prestamo de libros?: {es_elegible_prestamo}')
