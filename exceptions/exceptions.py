try:
    divisor = int(input("Ingresa un numero divisor: "))
    result = 100 / divisor
    print(f"El resultado es: {result}")
except ZeroDivisionError as e:
    print(f"Error en: {e} No se puede dividir entre cero.")
except ValueError:
    print("Error: Debes ingresar un número entero.")