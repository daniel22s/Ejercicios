# Crea una lista de nombres y agrégales nuevos con `append()`.
# Elimina uno con `remove()`.
# BONUS: ordénala alfabéticamente y muestra la longitud con `len()`.

list_names = ["Jose","angel","Jeremy","Oscar","Danna"]
list_names.append("Rosa")
list_names.append("Beto")
list_names.append("Anghela")
print(list_names)

list_names.remove("Beto")
print(list_names)

list_names.sort()
print(list_names)
print(len(list_names))