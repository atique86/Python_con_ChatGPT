# Programa: Ejemplo de la creación de archivos en Python

# Este programa crea un archivo de texto, escribe contenido en él y luego lo lee.

# Crear archivo
nombre_archivo = "ejemplo_archivo.txt"

# Abrir el archivo en modo escritura ('w') y usar el metodo with para asegurar el cierre adecuado del archivo
with open(nombre_archivo, 'w', encoding='utf-8') as archivo:
    archivo.write("Hola, este es un ejemplo de creación de archivos en Python.\n")
    archivo.write("Esta es la segunda línea del archivo.\n")

""" archivo = open(nombre_archivo, 'w')
archivo.write("Hola, este es un ejemplo de creación de archivos en Python.\n")
archivo.write("Esta es la segunda línea del archivo.\n")
archivo.close() """

print(f"Archivo '{nombre_archivo}' creado y contenido escrito.")
