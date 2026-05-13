from cliente_dao import ClienteDAO
from cliente import Cliente

print(" **** Zona Fit App ****")
opcion = None

while opcion != 5:
    print(f''' Menú:
          1. Listar clientes
          2. Agregar cliente
          3. Actualizar cliente
          4. Eliminar cliente
          5. Salir''')
    try:
        opcion = int(input("Ingrese una opción: "))

        if opcion == 1:
            clientes = ClienteDAO.seleccionar()
            print("Clientes:")
            for cliente in clientes:
                print(cliente)

        elif opcion == 2:
            nombre = input("Ingrese el nombre del cliente: ")
            apellido = input("Ingrese el apellido del cliente: ")
            membresia = int(input("Ingrese el monto de la membresía: "))
            cliente_nuevo = Cliente(nombre=nombre, apellido=apellido, membresia=membresia)
            clientes_insertados = ClienteDAO.insertar(cliente_nuevo)
            print(f'Clientes insertados: {clientes_insertados}')

        elif opcion == 3:
            id_cliente_var = int(input("Ingrese el ID del cliente a actualizar: "))
            nombre = input("Ingrese el nuevo nombre del cliente: ")
            apellido = input("Ingrese el nuevo apellido del cliente: ")
            membresia = int(input("Ingrese el nuevo monto de la membresía: "))
            cliente_actualizar = Cliente(id_cliente_var, nombre, apellido, membresia)
            clientes_actualizados = ClienteDAO.actualizar(cliente_actualizar)
            print(f'Clientes actualizados: {clientes_actualizados}')

        elif opcion == 4:
            id_cliente_var = int(input("Ingrese el ID del cliente a eliminar: "))
            cliente_eliminar = Cliente(id_cliente_var)
            clientes_eliminados = ClienteDAO.eliminar(cliente_eliminar)
            print(f'Clientes eliminados: {clientes_eliminados}')

        elif opcion == 5:
            print("Saliendo de la aplicación...")

        else:
            print("Opción no válida. Por favor, ingrese una opción del 1 al 5.")

    except ValueError:
        print("Error: Debe ingresar un número válido.")
    except Exception as e:
        print(f"Ocurrió un error: {e}")
