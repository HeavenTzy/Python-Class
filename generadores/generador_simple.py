def my_generator():
    yield 1
    yield 2
    yield 3

# Creamos un generador que devuelve los números del 1 al 3
for i in my_generator():
    print(i)