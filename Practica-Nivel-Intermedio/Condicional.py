#Crea un programa que pida la edad y diga si eres mayor o menor de edad. 
# Si tienes más de 60, muestra "Eres adulto mayor".
while True:
    try:
        age = int(input("Ingrese su edad(0 para salir):"))
        
        if age == 0:
            print("Programa finalizado. 👋")
            break
        
        if(age >= 18 and age <= 59 ):
            print("Eres mayor de edad")
        elif(age >=60):
            print("Eres adulto mayor")
        else:
            print("Eres menor de edad")
        
    except ValueError:
        print("Error: Tiene que ser un numero entero")