numbers = {1:"uno", 2:"dos", 3:"tres"}
print (numbers[2])

information = {"nombre": "Jesus",
               "Apellido": "Aponte",
               "Altura": 1.88,
               "Edad": 21}

print (information)
del information ["Edad"]
print (information)

claves = information.keys()
print (claves)
print (type(claves))

values = information.values()
print (values)

pairs = information.items()
print (pairs)

contacts = {"Jesus":{
               "Apellido": "Aponte",
               "Altura": 1.88,
               "Edad": 21},
               
            "Diego":{
               "Apellido": "Maya",
               "Altura": 1.78,
               "Edad": 20},

            "Alexander":{
               "Apellido": "Berrio",
               "Altura": 1.75,
               "Edad": 19}}

print (contacts["Jesus"])