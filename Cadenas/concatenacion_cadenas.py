# Programa: Ejemplo de concatenación de cadenas en Python

# Concatenación usando el operador +
cadena1 = "Hola"
cadena2 = "Mundo"
resultado1 = cadena1 + ", " + cadena2 + "!"
print(resultado1)  # Salida: Hola, Mundo!

# Concatenación usando f-strings (Python 3.6+)
nombre = "Ana"
edad = 30
resultado2 = f"{nombre} tiene {edad} años."
print(resultado2)  # Salida: Ana tiene 30 años.

# Concatenación usando el método join()
partes = ["Python", "es", "genial"]
resultado3 = " ".join(partes)
print(resultado3)  # Salida: Python es genial

# Concatenación usando el operador %
ciudad = "Madrid"
pais = "España"
resultado4 = "%s está en %s." % (ciudad, pais)
print(resultado4)  # Salida: Madrid está en España.

# Concatenación usando el método format()
animal = "gato"
color = "negro"
resultado5 = "El {} es de color {}.".format(animal, color)
print(resultado5)  # Salida: El gato es de color negro.
