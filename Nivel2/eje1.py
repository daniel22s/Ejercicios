# 1. Crea una función que reciba una lista y devuelva solo los números pares.
def list_par(list):
    return [num for num in list if num % 2 == 0]

lista = [1,2,3,4,5,6,7,8]
print(list_par(lista))