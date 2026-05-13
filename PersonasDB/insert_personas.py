import mysql.connector

personas_db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="admin",
    database="personas_db"
)

# Crear un cursor para ejecutar consultas
cursor = personas_db.cursor()

# Datos de ejemplo para insertar en la tabla "personas"
nombres = ["Juan", "María", "Carlos", "Ana"]
apellidos = ["Pérez", "Gómez", "López", "Sánchez"]
edades = [30, 25, 28, 22]

# Insertar los datos en la tabla "personas"
for i in range(len(nombres)):
    insert_query = "INSERT INTO personas (nombre, apellido, edad) VALUES (%s, %s, %s)"
    values = (nombres[i], apellidos[i], edades[i])
    cursor.execute(insert_query, values)
    contador = contador + 1 if 'contador' in locals() else 1
    print(f"Registro insertado: {values}")
    
# Confirmar los cambios en la base de datos
personas_db.commit()
print(f"{contador} registros insertados en la tabla 'personas'.")

# Cerrar el cursor y la conexión a la base de datos
cursor.close()
personas_db.close()
