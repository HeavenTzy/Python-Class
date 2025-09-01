squares = [x**2 for x in range(1,11)]

#print ("Cuadrados: ", squares)

celsius = [0, 10, 20, 30, 40]
farenheit = [(temp * 9/5) *32 for temp in celsius]
#print ("Temperatura en grados Farenheit: ", farenheit)

#Numeros pares
evens = [x for x in range (1,21) if x%2 == 0]
print (evens)

#Numeros impares
evens = [x for x in range (1,21) if x%2 != 0]
print (evens)

matriz = [[1,2,3],
          [4,5,6],
          [7,8,9]]

transposed = [[c [i] for c in matriz] for i in range (len(matriz[0]))]

print (matriz)
print (transposed)