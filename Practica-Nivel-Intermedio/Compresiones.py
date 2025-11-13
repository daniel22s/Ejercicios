# -  Crea una lista `[x for x in range(1, 11)]`
# -  Crea una nueva lista solo con los pares.
# -  BONUS: crea una lista con los cuadrados de los números del 1 al 10.


list = [x for x in range(1,11)]
print(list)

list_new = [x for x in range(1,11) if x%2 == 0]
print(list_new)

list_cuadrado = [x**2 for x in range(1,11)]
print(list_cuadrado)
