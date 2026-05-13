# Programa: Ejemplo de la lectura de archivos en Python
# Este programa lee el contenido de un archivo de texto y lo muestra en la consola.

print("\nIntentando leer un archivo...")

# Nombre del archivo a leer
nombre_archivo = "ejemplo_archivo.txt"
# Abrir el archivo en modo lectura ('r') y usar el metodo with para asegurar el cierre adecuado del archivo
try:
    with open(nombre_archivo, 'r') as archivo:
        # Leer todas las lineas del archivo
        print(archivo.readlines())
        # Leer todo el contenido del archivo usando el metodo read()
        archivo.seek(0)  # Regresa el cursor al inicio ya que con readlines() se movio al final
        contenido = archivo.read() 
    print(f"\nContenido del archivo '{nombre_archivo}':")
    print(contenido)
except FileNotFoundError as e:
    print(f"Error: El archivo '{nombre_archivo}' no se encontró.")
    print(f"Detalles del error: {e}")
    