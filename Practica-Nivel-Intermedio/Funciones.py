#Crea una función que reciba dos números y devuelva su suma.
#Crea otra que devuelva el número mayor de tres valores.
#BONUS: usa args para sumar varios números.

def suma(a,b):
    return a+b

def mayor(a,b,c):
    if a > b and a > c:
        return a
    elif b>a and b>c:
        return b
    else:
        return c
    
def suma_x(*nums):
    return sum(nums)

