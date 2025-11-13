#Usa `lambda` para elevar un número al cuadrado.
#Usa `map()` y `lambda` para elevar todos los elementos de una lista.
#Usa `filter()` con `lambda` para quedarte con los pares.
cuadrado = lambda x : x**2
print(cuadrado(2))

lista = [1,2,3,4,5]
lista_pordos = map(lambda x : x**2,lista)
print(list(lista_pordos))

lista_pares = filter(lambda x : x % 2 == 0,lista)
print(list(lista_pares))
