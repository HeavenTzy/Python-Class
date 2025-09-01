numbers = [1,2,3,4,5,6]

for i in numbers:
    print ("Aqui i es igual a: ", i+1)

for i in range (10):
    print (i)

fruits = ["manzana", "pera", "Naranja", "Uva", "Tomate"]

for fruta in fruits:
    print (fruta)
    if fruits == "Naranja":
        print ("Es una naranja")


X = 0
while X < 5:
    if X == 3:
        break
    print (X)
    X += 1
    
numbers = [1,2,3,4,5,6]
for i in numbers:
    if i == 3:
        continue
    print ("Aqui i es igual a: ", i)
