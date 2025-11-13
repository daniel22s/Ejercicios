# - [ ]  Crea una tupla con 5 elementos.
# - [ ]  Intenta modificar un elemento y observa el error.
# - [ ]  Convierte la tupla en lista, edítala y vuelve a convertirla en tupla.

tupla = (1,2,3,4,5)
print(tupla[0] == 2)

new_list = list(tupla)
new_list[0] = 2
print(tuple(new_list))