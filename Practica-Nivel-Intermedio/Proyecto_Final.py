# - [ ]  Permite agregar, listar y eliminar estudiantes.
# - [ ]  Cada estudiante tiene nombre, edad y nota.
# - [ ]  Usa clases, funciones, y manejo de errores.
# - [ ]  Guarda los datos en un archivo `.txt`.

class Estudiante:
    
    def __init__(self):
        self.name = input("Ingrese el nombre del estudiante: ")
        while True:
            try:
                self.age = int(input(f"Ingrese la edad de {self.name}: "))
                if self.age > 0:
                    break
            except ValueError:
                print("Error, ingrese edad mayor a 0")
        self.notas = []
        
        print(f"Ingreso de Notas del Estudiante {self.name}")
        print("Escriba 'Salir' para terminar. ")
        
        while True:
            est_notas = input("Ingrese la nota del estudiante: ")
            
            if est_notas.lower() == "salir":
                break
            
            try:
                nota_float = float(est_notas)
                self.notas.append(nota_float)
                print(f"Nota {nota_float} agregada.")
            except ValueError:
                print("Error: Por favor ingrese un número o escriba 'fin'.")
    
    #Metodo mostrar_Info
    def mostrar_info(self):
        print("Informacion del Estudiante")
        print(f"Nombre: {self.name}")
        print(f"Edad: {self.age}")
        print(f"Notas: {self.notas}")
        

list_alum = []
print("-----------------Sistema de Estudiantes-------------------------")
while True:
    print("Elija una opcion: ")
    print("1.- Agregar Estudiante")
    print("2.- Listar Estudiantes")
    print("3.- Eliminar Estudiante")
    print("4.- Salir")
    
    try:
        opcion = input("Ingrese una opcion: ")
    
        if opcion == "4" :
            print("Saliendo...")
            break
        
        if opcion == "1":
            nuevo_estu = Estudiante()
            list_alum.append(nuevo_estu)
        elif opcion == "2":
            for estu in list_alum:
                estu.mostrar_info()
                print("--------------------")
        elif opcion == "3":
            estu_eliminado = int(input(f"Ingrese la posicion del estudiante que desea eliminar:(1 al {len(list_alum)}) "))
            estu_eliminado = estu_eliminado - 1
            list_alum.pop(estu_eliminado)
            print("Estudiante eliminado")
    except : 
        print("Error")
        
with open("Estudiantes.txt","w") as file:
    for e in list_alum:
        info = e.mostar_info()
        file.write(info)