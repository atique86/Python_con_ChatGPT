# Programa: Ejemplo de la creación de archivos en modo exclusivo en Python
# Este programa intenta crear un archivo en modo exclusivo, lo que significa que el archivo no debe existir previamente.

print("\nIntentando crear un archivo en modo exclusivo...")

# Nombre del archivo a crear
nombre_archivo = "archivo_exclusivo.txt"
# Intentar crear el archivo en modo exclusivo ('x')
try:
    with open(nombre_archivo, 'x') as archivo:
        archivo.write("Este archivo fue creado en modo exclusivo.\n")
        archivo.write("Esta es la segunda línea del archivo.\n")
    print(f"Archivo '{nombre_archivo}' creado exitosamente.")
except FileExistsError as e:
    print(f"Error: El archivo '{nombre_archivo}' ya existe. No se puede crear en modo exclusivo.")
    print(f"Detalles del error: {e}")