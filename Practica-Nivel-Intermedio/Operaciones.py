# - [ ]  Crea un archivo `operaciones.py` con funciones `sumar`, `restar`, `multiplicar`.
# - [ ]  Impórtalo en otro archivo y úsalas.

def sumar(*nums):
    total = sum(nums)
    return total

def restar(*num):
    if len(num) == 0 :
        return 0
    total = num[0]
    for i in num[1:]:
        total -= i
    return total

def multiplicar(*num):
    if len(num) == 0 :
        return 0 
    total = 1
    for i in num:
        total *= i
    return total