from empleado import Empleado
from empresa import Empresa


print('\n **** Sistema de Empleados **** ')

# Crear una instancia de una empresa
empresa1 = Empresa('Mi Empresa S.A.')

# Contratar empleados
empresa1.contratar_empleado('Juan Pérez', 'Ventas')
empresa1.contratar_empleado('María Gómez', 'Marketing')
empresa1.contratar_empleado('Carlos Ruiz', 'Ventas')
empresa1.contratar_empleado('Ana Torres', 'Recursos Humanos')
empresa1.contratar_empleado('Luis Fernández', 'Marketing')

# Obtener el número de empleados de la empresa
print(f'Número total de empleados en la empresa: {Empleado.obtener_contador_empleados()}')

# Obtener el número de empleados en el departamento de Ventas
print(f'Número de empleados en Ventas: {empresa1.obtener_numero_empleados_departamento("Ventas")}')

# Mostrar todos los empleados de la empresa
empresa1.mostrar_empleados()