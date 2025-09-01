#Calculadora con funciones

# Definición de funciones para operaciones matemáticas

def add_suma(a,b):
    """
    Función que suma dos números.
    """
    return a + b

def add_resta(a,b):
    """
    Función que resta dos números.
    """
    return a - b

def add_multiplicacion(a,b):
    """
    Función que multiplica dos números.
    """
    return a * b

def add_division(a,b):      
    """
    Función que divide dos números.
    """
    if b == 0:
        return "Error: División por cero"
    else:
        return a / b
    
def add_potencia(a,b):    
    """
    Función que eleva un número a la potencia de otro.
    """
    return a ** b

def add_raiz(a,b):  
    """
    Función que calcula la raíz enésima de un número.
    """
    if a < 0 and b % 2 == 0:
        return "Error: Raíz par de número negativo"
    else:
        return a ** (1 / b)
    
def add_factorial(n):
    """
    Función que calcula el factorial de un número.
    """
    if n < 0:
        return "Error: Factorial de número negativo"
    elif n == 0 or n == 1:
        return 1
    else:
        factorial = 1
        for i in range(2, n + 1):
            factorial *= i
        return factorial   
    
def calculator():

    a = float(input("Introduce el primer número: "))
    b = float(input("Introduce el segundo número: "))

    option = int(input("Elige una opción (1-7): 1.Suma 2.Resta 3.Multiplicación 4.División 5.Potencia 6.Raíz 7.Factorial: "))

    if option == 1:
        print(f"Suma: {add_suma(a, b)}")
    elif option == 2:
        print(f"Resta: {add_resta(a, b)}")
    elif option == 3:
        print(f"Multiplicación: {add_multiplicacion(a, b)}")
    elif option == 4:
        print(f"División: { add_division(a, b)}")
    elif option == 5:
        print(f"Potencia: {add_potencia(a, b)}")
    elif option == 6:
        print(f"Raíz: {add_raiz(a, b)}")
    elif option == 7:
        print(f"Factorial: {add_factorial(a)}")
    else:
        print("Opción no válida")

calculator()
# Fin de la calculadora
