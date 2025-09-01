to_do = ["Dirigirnops al hotel",
         "Ir a comer",
         "Sacar al perro",
         "Tender la cama"]

print (to_do)
numbers = [1,2,3,4, "cinco"]
print (type(numbers))

mix = ["uno", 2, 3.14, True, [1,2,3]]
print (mix)
print (len(mix))
print ("Cadenas", mix[4])

print (mix[2:])
print(mix)  
mix.append(False)  
print(mix)  
mix.append(["a", "b"])  
print(mix)  
mix.insert(1, ["a", "b"])  
print(mix)  
print(numbers) 
del numbers [-1]
print(numbers) 
del numbers [:2]
print(numbers) 
del numbers
print(numbers) 