# - [ ]  Crea tu propia excepción `EdadInvalidaError` si la edad ingresada es negativa.
# - [ ]  Usa `raise EdadInvalidaError("Edad no puede ser negativa")`.

class EdadInvalidaError(Exception):
    pass

try:
    age = int(input("Ingrese su edad: "))
    
    if age < 0 :
        raise EdadInvalidaError("Edad no puede ser negativa")
    else:
        print(f"Tu edad es {age}")
except EdadInvalidaError as error:
    print(error)
finally:
    print("Proceso Terminado")
    


