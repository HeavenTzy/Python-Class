def fibonacci(limit):
    a, b = 0, 1
    while a < limit:
        yield a
        a, b = b, a + b

for num in fibonacci(1000):
    print(num)
# Generador de Fibonacci hasta un límite