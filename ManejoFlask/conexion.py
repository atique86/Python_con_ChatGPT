from mysql.connector import pooling
from mysql.connector import Error

class Conexion:
    DATABASE = 'ZONA_FIT_DB'
    USERNAME = 'root'
    PASSWORD = 'admin'
    BD_PORT = '3306'
    HOST = 'localhost'
    POOL_SIZE = 5
    POOL_NAME = 'zona_fit_pool'
    POOL = None
    
    @classmethod
    def obtener_pool(cls):
        if cls.POOL is None: # Verificar si el pool ya ha sido creado
            try:
                cls.POOL = pooling.MySQLConnectionPool(
                    pool_name=cls.POOL_NAME,
                    pool_size=cls.POOL_SIZE,
                    host=cls.HOST,
                    database=cls.DATABASE,
                    user=cls.USERNAME,
                    password=cls.PASSWORD,
                    port=cls.BD_PORT
                )
                return cls.POOL
            except Exception as e:
                print(f"Error al crear el pool de conexiones: {e}")               
        else:
            return cls.POOL

    @classmethod
    def obtener_conexion(cls):
        pool = cls.obtener_pool()
        if pool is None:
            print("No se pudo obtener el pool de conexiones")
            return None
        try:
            conexion = pool.get_connection()
            return conexion
        except Error as e:
            print(f"Error al obtener una conexión del pool: {e}")
            return None
        
    @classmethod
    def cerrar_conexion(cls, conexion):
        if conexion is not None:
            try:
                conexion.close()
            except Error as e:
                print(f"Error al cerrar la conexión: {e}")
    
                
if __name__ == "__main__":
    # Prueba de conexión    
    pool = Conexion.obtener_pool()
    conexion = Conexion.obtener_conexion()
    if conexion is not None:
        print("Conexión exitosa")
        print(f'Pool:{pool}')
        print(f'Conexión:{conexion}')        
        Conexion.cerrar_conexion(conexion)
        print("Conexión cerrada")     
    else:
        print("No se pudo establecer la conexión")