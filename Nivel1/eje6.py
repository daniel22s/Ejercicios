# 6. Escribe una función que reciba un número y devuelva su factorial.
def factorial(number):
    contador=1
    for i in range (1,number+1):
        contador = contador * i
    return print(f"El factorial de {number} es : {contador}")

factorial(5)