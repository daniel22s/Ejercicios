#Imprime los números del 1 al 20. Muestra solo los pares.
# Usa range(1, 51, 2) para imprimir los impares.

for i in range (1, 21):
    if (i % 2 == 0):
        print(i ,end=" ")

for i in range (1, 21):
    if (i % 2 != 0):
        print(i , end=" ")