# - [ ]  Crea una clase `Estudiante(Persona)` con atributo `nota`.
# - [ ]  Agrega un método `mostrar_info()` que imprima todos sus datos.
# - [ ]  Crea una lista con varios objetos `Estudiante`.
# - [ ]  Encuentra quién tiene la mejor nota.
# - [x]  Guarda los datos de los estudiantes en un archivo `.txt` usando `with open()`.
# - [x]  Luego léelos y muéstralos en pantalla.

class Persona():
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Estudiante(Persona):
    def __init__(self, name, age, nota):
        super().__init__(name, age)
        self.nota = nota
    
    def mostrar_info(self): 
        print(f"Nombre: {self.name} \nEdad: {self.age} \nNota: {self.nota}")

e1 = Estudiante("Jose", 20, 21)
e2 = Estudiante("Anghela", 21, 20)
e3 = Estudiante("Danna", 15, 16)
e4 = Estudiante("Beto", 22, 23) 

list_estudiantes = [e1, e2, e3, e4]


mejor_estudiante = list_estudiantes[0] 

for estudiante_actual in list_estudiantes:
    
    if estudiante_actual.nota > mejor_estudiante.nota:

        mejor_estudiante = estudiante_actual

print("--- El mejor estudiante es: ---")
mejor_estudiante.mostrar_info()


with open("Info_Estudiante.txt","w") as info:
    info.write("Name,Age,Nota\n")
    for e in list_estudiantes:
        texto = f"{e.name},{e.age},{e.nota}\n"
        info.write(texto)
        
leer = open("Info_Estudiante.txt")
print(leer.read())