# - [ ]  Crea un programa que divida dos números.
# - [ ]  Usa `try` y `except` para manejar división por cero.
# - [ ]  BONUS: usa `finally` para imprimir "Proceso terminado".

try:
    n1=float(input("Ingrese el numero: "))
    n2=float(float(input("Ingrese el siguiente numero: ")))
    
    print(n1/n2)
    
except ZeroDivisionError:
    print("No se puede hacer una divison entre 0")
finally:
    print("Proceso Terminado")
    
    