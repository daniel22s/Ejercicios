# 3. Simula una calculadora básica (suma, resta, multiplicación, división).
def suma(n1,n2):
    return n1+n2
def resta(n1,n2):
    return n1-n2
def multiplicacion(n1,n2):
    return n1 * n2
def division(n1,n2):
    if n2 == 0:
        return "No se puede divir por cero."
    return n1/n2

def calculadora():
    
    print("---Calculador Basica---")
    
    while True:
        print("1. Sumar")
        print("2. Restar")
        print("3. Multiplicar")
        print("4. Division")
        print("5. Salir")
        
        opcion = input("Ingrese la opcion: ")

        if opcion == '5' :
            print("Saliendo...")
            break
        
        if opcion in ('1','2','3','4'):
            try:
                n1 = float(input("Ingrese el primer numero: "))
                n2 = float(input("Ingrese el segundo numero: "))
            except ValueError:
                print("Error. Ingrese un numero")
                continue
                
            if opcion == '1':
                print(suma(n1,n2))
            elif opcion == '2':
                print(resta(n1,n2))
            elif opcion == '3':
                print(multiplicacion(n1,n2))
            elif opcion == '4' :
                print(division(n1,n2))
        else:
            print("Opcion no valida")
            
calculadora()