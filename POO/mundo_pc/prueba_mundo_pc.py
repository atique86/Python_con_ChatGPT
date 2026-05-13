from computadora import Computadora
from monitor import Monitor
from orden import Orden
from raton import Raton
from teclado import Teclado


print(' **** Mundo PC **** ')

# Crear una primer orden
teclado1 = Teclado('Dell', 'USB')
raton1 = Raton('HP', 'Bluetooth')
monitor1 = Monitor('Samsung', 27)
computadora1 = Computadora('PC Gamer', monitor1, teclado1, raton1)

teclado2 = Teclado('Acer', 'USB')
raton2 = Raton('Logitech', 'USB')
monitor2 = Monitor('LG', 24)
computadora2 = Computadora('PC Oficina', monitor2, teclado2, raton2)

computadoras_orden1 = [computadora1, computadora2]
orden1 = Orden(computadoras_orden1)
print(orden1)

# Crear una segunda orden
teclado3 = Teclado('Asus', 'Bluetooth')
raton3 = Raton('Razer', 'USB')
monitor3 = Monitor('BenQ', 32)
computadora3 = Computadora('PC Edicion', monitor3, teclado3, raton3)
computadora4 = Computadora('PC Multimedia', monitor2, teclado1, raton2)
computadora5 = Computadora('PC Basica', monitor1, teclado2, raton1)
computadoras_orden2 = [computadora3, computadora4, computadora5]
orden2 = Orden(computadoras_orden2)
print(orden2)