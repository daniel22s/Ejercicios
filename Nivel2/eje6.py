# 1. La lista de tuplas (nombre, edad)
lista_personas = [
    ("Ana", 34),
    ("Luis", 22),
    ("Marta", 45),
    ("Juan", 19)
]

print(f"Lista original: {lista_personas}")

# 2. Usamos sorted() y la función lambda
#    - sorted() crea una NUEVA lista ordenada.
#    - key=lambda ... le dice cómo ordenar.
#
# La lambda: lambda tupla: tupla[1]
# - "lambda"     : indica que es una función anónima.
# - "tupla"      : es el nombre que le damos al parámetro (cada tupla, una por una).
# - "tupla[1]" : es lo que devuelve: el segundo elemento (la edad).

lista_ordenada = sorted(lista_personas, key=lambda tupla: tupla[1])


print(f"Lista ordenada por edad: {lista_ordenada}")