import mysql.connector

personas_db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="admin",
    database="personas_db"
)

# Crear un cursor para ejecutar consultas
cursor = personas_db.cursor()

# Datos de ejemplo para eliminar en la tabla "personas"
id_persona = 10  # ID de la persona a eliminar

# Eliminar el registro con el ID especificado
delete_query = "DELETE FROM personas WHERE id = %s"
cursor.execute(delete_query, (id_persona,))

# Confirmar los cambios en la base de datos
personas_db.commit()
print(f"Registro con ID {id_persona} eliminado.")

# Cerrar el cursor y la conexión a la base de datos
cursor.close()
personas_db.close()