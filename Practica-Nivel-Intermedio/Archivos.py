# - [ ]  Crea un archivo `.txt` y escribe texto con `open("archivo.txt", "w")`.
# - [ ]  Léelo con `"r"`.
# - [ ]  BONUS: usa `with open()` para cerrarlo automáticamente.

with open("archivo.txt", "w") as file:
    file.write("Archivo completado")

with open("archivo.txt","r") as file:
    print(file.read())
