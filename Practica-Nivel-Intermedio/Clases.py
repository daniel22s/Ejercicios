# - [ ]  Crea una clase `Persona` con atributos `nombre` y `edad`.
# - [ ]  Crea un método `saludar()` que imprima "Hola, soy (nombre)".

class Persona():
    
    def __init__(self,name,age):
        self.name = name
        self.age = age
    
    def saludar(self):
        print(f"Hola, soy {self.name}")
        