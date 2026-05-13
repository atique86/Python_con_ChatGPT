import os.path
from snack import Snack  # Importar aquí para evitar dependencias circulares

class ServicioSnacks:
    NOMBRE_ARCHIVO = "maquina_snacks_proyecto/snacks.txt"

    def __init__(self):
        self.snacks = []
        if os.path.isfile(self.NOMBRE_ARCHIVO):
            self.snacks = self.obtener_snacks()
        else:
            self.cargar_snacks_por_defecto()

    def cargar_snacks_por_defecto(self):
        self.snacks = [
            Snack("Papas Fritas", 1.50),
            Snack("Galletas", 1.00),
            Snack("Chocolatina", 2.00),
            Snack("Refresco", 1.75)
        ]
        self.guardar_snacks_archivo()

    def guardar_snacks_archivo(self):
        try:
            with open(self.NOMBRE_ARCHIVO, 'w', encoding='utf-8') as archivo:
                for snack in self.snacks:
                    archivo.write(snack.escribir_snack() + '\n')
        except Exception as e:
            print(f"Error al guardar los snacks: {e}")

    def obtener_snacks(self):
        snacks = []
        try:
            with open(self.NOMBRE_ARCHIVO, 'r', encoding='utf-8') as archivo:
                for linea in archivo:
                    _, nombre, precio = linea.strip().split(',')
                    snacks.append(Snack(nombre, float(precio)))
        except Exception as e:
            print(f"Error al leer los snacks: {e}")
        return snacks

    def agregar_snack(self, snack):
        self.snacks.append(snack)
        self.guardar_snacks_archivo()

    def listar_snacks(self):
        print("Listado de Snacks:")
        for snack in self.snacks:
            print(snack)

    def get_snacks(self):
        return self.snacks
