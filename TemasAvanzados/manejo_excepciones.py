# Programa: Ejemplo del uso de manejo de excepciones en Python
# Descripción: Este programa demuestra cómo manejar excepciones en Python usando try, except, else y finally.

print("\n**** Ejemplo de manejo de excepciones en Python ****")

def dividir_numeros(numerador, denominador):
    try:
        if denominador == 0:
            raise ZeroDivisionError("Denominador no puede ser cero.")
        
        resultado = numerador / denominador
        print("El resultado de la división es:", resultado)

    except ZeroDivisionError as e:
        print("Error:", e)

    except TypeError:
        print("Error: Los operandos deben ser números.")

    else:
        print("No se produjo ninguna excepción.")

    finally:
        print("Operación de división finalizada.\n")
        
# Pruebas de la función con diferentes casos
dividir_numeros(10, 2)      # Caso válido
dividir_numeros(10, 0)      # División por cero
dividir_numeros(10, 'a')    # Tipo incorrecto
dividir_numeros('x', 2)     # Tipo incorrecto
dividir_numeros(15.22, 3)      # Otro caso válido
