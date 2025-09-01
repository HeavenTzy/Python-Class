#Creamos iteradores para numeros impares

#Limite
limit = 100000000000000000000000000000

odd_itter = iter(range(0, limit + 1, 2))

#Recorremos el iterador
for i in odd_itter:
    print(i)