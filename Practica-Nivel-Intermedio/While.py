x = 1
while x <= 10:
    print(x, end=" ")
    x += 1

print("\n")  

while True:
    try:
        name = input("Ingrese un nombre (o 'salir' para terminar): ")

        if name.lower() == "salir":
            print("Programa finalizado 👋")

        if name.strip() == "":
            print("⚠️ No ingresaste un nombre, intenta otra vez.")

        print(f"Hola, {name} 👋")

    except ValueError:
        print("❌ Error: Valor ingresado incorrecto.")
