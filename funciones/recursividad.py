def factorial(n):
    """
    Función que calcula el factorial de un número de forma recursiva.
    """
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)
       
factorial_5 = print(factorial(5))