import mysql.connector

personas_db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="admin",
    database="personas_db"
)

# Crear un cursor para ejecutar consultas
cursor = personas_db.cursor()

# Ejecutar la consulta para seleccionar todos los registros de la tabla "personas"
select_query = "SELECT * FROM personas"
cursor.execute(select_query)

# Obtener todos los resultados de la consulta
resultados = cursor.fetchall()

# Imprimir los resultados
for persona in resultados:
    print(f"ID: {persona[0]}, Nombre: {persona[1]}, Apellido: {persona[2]}, Edad: {persona[3]}")
    
# Cerrar el cursor y la conexión a la base de datos
cursor.close()
personas_db.close()
