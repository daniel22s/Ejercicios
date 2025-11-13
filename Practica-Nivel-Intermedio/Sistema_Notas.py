# 📘 *Sistema de notas:*

# - [ ]  Crea un archivo que guarde el nombre y nota de estudiantes.
# - [ ]  Calcula el promedio de notas y guarda el resultado en un nuevo `.txt`.
print("--------------Sistema de Notas---------------------")
name = input("Ingrese su nombre: ")
notas = []

while True:
    try:
        
        print("1.- Ingresar notas. ")
        print("2.- Salir")
        opcion = input("Elija una opcion: ")
        
        if opcion == "2":
            break
        
        if opcion == "1":
            nota = float(input("Ingresar nota: "))
            notas.append(nota)
        
    except:
        print("Error")

with open("Alumno_Notas.txt", "w") as file:
    file.write(f"Alumno: {name}\n")
    file.write("Notas:\n")
    for nota in notas:
        file.write(f"- {nota}\n")

if len(notas) > 0:
    total = 0
    for pro in notas:
        total += pro

    promedio = total / len(notas)
    
    with open("Promedio.txt", "w") as pro:
        pro.write(f"El promedio del alumno {name} es : {promedio}")
    
    print(f"Promedio calculado y guardado: {promedio}")

else:
    with open("Promedio.txt", "w") as pro:
        pro.write(f"No se ingresaron notas para el alumno {name}.")
    print("No se ingresaron notas, no se puede calcular el promedio.")