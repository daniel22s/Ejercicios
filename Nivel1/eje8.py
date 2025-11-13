# 8. Cuenta cuántas vocales hay en una palabra ingresada por el usuario.
vowels = "aeiou"

chain = input("Ingrese una palabra: ")

counter = 0

for text in chain.lower():
    if text in vowels:
        counter+=1
print(f"En la palabra {chain} , hay {counter} vocales")