add = lambda a, b: a + b
print(add(5, 3))

multiply = lambda a, b: a * b
print(multiply(5, 3))

#Cuadrado de un número
number = range(11)
square = list(map(lambda x: x**2, number))
print("Cuadrados: ", square)

#Obtener numeros pares de una lista
numeros_pares = list(filter(lambda x: x % 2 == 0, number))
print("Numeros pares: ", numeros_pares)