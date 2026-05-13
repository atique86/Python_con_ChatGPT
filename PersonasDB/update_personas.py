import mysql.connector

personas_db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="admin",
    database="personas_db"
)

# Crear un cursor para ejecutar consultas
cursor = personas_db.cursor()

# Datos para actualizar en la tabla "personas"
id_persona = 10  # ID de la persona a actualizar
nuevo_nombre = "Luis"
nuevo_apellido = "Martínez"
nueva_edad = 35

# Actualizar los datos en la tabla "personas"
update_query = "UPDATE personas SET nombre = %s, apellido = %s, edad = %s WHERE id = %s"
values = (nuevo_nombre, nuevo_apellido, nueva_edad, id_persona)
cursor.execute(update_query, values)

# Confirmar los cambios en la base de datos
personas_db.commit()

print(f"Registro con ID {id_persona} actualizado: {values}")
# Cerrar el cursor y la conexión a la base de datos
cursor.close()
personas_db.close()
