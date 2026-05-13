# Programa: Ejemplo para agregar información a un archivo existente en Python
# Este programa abre un archivo existente en modo de adición ('a') y agrega nuevas líneas de texto al final del archivo sin sobrescribir el contenido existente.

print("\nIntentando agregar información a un archivo existente...")
# Nombre del archivo al que se le agregará información
nombre_archivo = "ejemplo_archivo.txt"
# Abrir el archivo en modo de adición ('a') y usar el metodo with para asegurar el cierre adecuado del archivo
try:
    with open(nombre_archivo, 'a', encoding='utf-8') as archivo:
        archivo.write("Esta línea se agregó al final del archivo.\n")
        archivo.write("Otra línea adicional para el archivo.\n")
    print(f"Información agregada exitosamente al archivo '{nombre_archivo}'.")
except FileNotFoundError as e:
    print(f"Error: El archivo '{nombre_archivo}' no se encontró. No se puede agregar información.")
    print(f"Detalles del error: {e}")
