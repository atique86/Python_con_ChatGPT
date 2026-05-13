from typing import Any
from conexion import Conexion
from cliente import Cliente

class ClienteDAO:
    SELECCIONAR = 'SELECT * FROM cliente ORDER BY id'
    SELECCIONAR_POR_ID = 'SELECT * FROM cliente WHERE id=%s'
    INSERTAR = 'INSERT INTO cliente(nombre, apellido, membresia) values (%s, %s, %s)'
    ACTUALIZAR = 'UPDATE cliente SET nombre=%s, apellido=%s, membresia=%s WHERE id=%s'
    ELIMINAR = 'DELETE FROM cliente WHERE id=%s'
    
    @classmethod
    def seleccionar(cls):
        conexion = None
        cursor = None
        try:
            conexion = Conexion.obtener_conexion()
            cursor = conexion.cursor() # type: ignore
            cursor.execute(cls.SELECCIONAR)
            registros = cursor.fetchall()
            # Mapeo de clase-tabla cliente
            clientes = []
            for registro in registros:
                cliente = Cliente(registro[0], registro[1], registro[2], registro[3])
                clientes.append(cliente)
            return clientes
        except Exception as e:
            print(f'Ocurrio un error al seleccionar clientes: {e}')
            return []
        finally:
            if conexion is not None and cursor is not None:
                cursor.close()
                Conexion.cerrar_conexion(conexion)
                
    @classmethod
    def seleccionar_por_id(cls, id):
        conexion = None
        cursor = None
        try:
            conexion = Conexion.obtener_conexion()
            cursor = conexion.cursor() # type: ignore
            valores = (id,)
            cursor.execute(cls.SELECCIONAR_POR_ID, valores)
            registro = cursor.fetchone()
            cliente = Cliente(registro[0], registro[1], registro[2], registro[3])
            return cliente
        except Exception as e:
            print(f'Ocurrió un error al seleccionar el cliente por id: {e}')
        finally:
            if conexion is not None and cursor is not None:
                cursor.close()
                Conexion.cerrar_conexion(conexion)
                
    @classmethod
    def insertar(cls, cliente):
        conexion = None
        cursor = None
        try:
            conexion = Conexion.obtener_conexion()
            cursor = conexion.cursor()  # type: ignore
            valores = (cliente.nombre, cliente.apellido, cliente.membresia)
            cursor.execute(cls.INSERTAR, valores)
            if conexion is not None:
                conexion.commit()
            return cursor.rowcount
        except Exception as e:
            print(f'Ocurrió un error al intentar insertar un cliente: {e}')
        finally:
            if conexion is not None and cursor is not None:
                cursor.close()
                Conexion.cerrar_conexion(conexion)
                
    @classmethod
    def actualizar(cls, cliente) -> Any | None:
        conexion = None
        cursor = None
        try:
            conexion = Conexion.obtener_conexion()
            cursor = conexion.cursor()  # type: ignore
            valores = (cliente.nombre, cliente.apellido, cliente.membresia, cliente.id)
            cursor.execute(cls.ACTUALIZAR, valores)
            if conexion is not None:
                conexion.commit()
            return cursor.rowcount
        except Exception as e:
            print(f'Ocurrió un error al intentar insertar un cliente: {e}')
        finally:
            if conexion is not None and cursor is not None:
                cursor.close()
                Conexion.cerrar_conexion(conexion)
    
    @classmethod
    def eliminar(cls, cliente):
        conexion = None
        cursor = None
        try:
            conexion = Conexion.obtener_conexion()
            cursor = conexion.cursor()  # type: ignore
            valores = (cliente.id,)
            cursor.execute(cls.ELIMINAR, valores)
            if conexion is not None:
                conexion.commit()
            return cursor.rowcount
        except Exception as e:
            print(f'Ocurrió un error al intentar eliminar un cliente: {e}')
        finally:
            if conexion is not None and cursor is not None:
                cursor.close()
                Conexion.cerrar_conexion(conexion)
                
if __name__ == '__main__':
    
    """ # Insertar cliente
    cliente1 = Cliente(nombre='Alejandra', apellido='Barbosa', membresia=300)
    clientes_insertados = ClienteDAO.insertar(cliente1)
    print(f'Clientes insertados: {clientes_insertados}') """
    
    # Actualizar cliente
    cliente_actualizar = Cliente(3, 'Alexandra', 'Barbosa', 400)
    clientes_actualizados = ClienteDAO.actualizar(cliente_actualizar)
    print(f'Clientes actualizados: {clientes_actualizados}')
    
    # Seleccionar los clientes
    clientes = ClienteDAO.seleccionar()
    for cliente in clientes:
        print(cliente)
        
    # Eliminar cliente
    cliente_eliminar = Cliente(3)
    clientes_eliminados = ClienteDAO.eliminar(cliente_eliminar)
    print(f'Clientes eliminados: {clientes_eliminados}')
                