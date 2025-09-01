def fibonacci(n):
    """
    Función que calcula el n-ésimo número de Fibonacci.
    """
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return fibonacci(n - 1) + fibonacci(n - 2)
    
number = int(input("Introduce un número: "))
fibonacci_number = fibonacci(number)
print(f"El número de Fibonacci en la posición {number} es: {fibonacci_number}")