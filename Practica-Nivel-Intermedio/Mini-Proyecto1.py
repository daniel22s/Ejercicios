#📘 *Crea un menú interactivo:*
#1. Opción para sumar
#2. Opción para multiplicar
#3. Opción para salirUsa funciones y `while True`.
def suma(a,b):
    return a + b

def multiplicar(a,b):
    return a * b

print("----------------Calculadora--------------------------")
while True:
    try:
        print("\nElije una opcion:") 
        print("1.- Multiplicar")
        print("2.- Sumar")
        print("3.- Salir")
        
        opcion = int(input("Elije una opcion: "))
        
        if opcion == 3:
            print("Saliendo..")
            break
        
        if opcion == 1 or opcion == 2:
            num1 = float(input("Ingrese el primer numero: "))
            num2 = float(input("Ingrese el segundo numero: ")) 
            
            if opcion == 1 : 
                print(f"El resultado de la multiplicación es: {multiplicar(num1,num2)}")
            elif opcion == 2:
                print(f"El resultado de la suma es: {suma(num1,num2)}")
        
        else:
            print("Opcion no existente, intente de nuevo")
    except ValueError:
        print("Error: Por favor, ingrese solo números.")