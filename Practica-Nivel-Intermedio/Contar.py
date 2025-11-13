# - [ ]  Escribe un programa que lea un texto y cuente cuántas veces aparece una palabra.
#     (💡 Este puedes mejorarlo con `split()` y un contador.)

# --- 1. Preparación (Crear el archivo de ejemplo) ---

# Texto que vamos a guardar
texto_para_escribir = "Hola, este es un texto de prueba. Hacemos esta prueba para contar la palabra 'prueba'."

# Usamos 'w' (write) para crear/sobrescribir el archivo
with open("conteo_palabras.txt", "w") as file:
    file.write(texto_para_escribir)


# --- 2. Lectura, Conteo y Resultado ---

palabra_a_buscar = "prueba"
contador = 0

# Usamos 'r' (read) para leer el archivo que acabamos de crear
with open("conteo_palabras.txt", "r") as file:
    
    # 1. Leemos todo el contenido del archivo
    contenido = file.read()
    print(f"Texto original: {contenido}")
    
    # 2. LIMPIEZA (¡Paso clave!)
    # Convertimos todo a minúsculas para que "Prueba" y "prueba" cuenten igual
    contenido_limpio = contenido.lower()
    
    # Opcional pero recomendado: quitar puntuación
    contenido_limpio = contenido_limpio.replace(".", "").replace(",", "")
    
    # 3. La pista: .split()
    # Convertimos el string gigante en una LISTA de palabras individuales
    lista_de_palabras = contenido_limpio.split()
    
    print(f"Lista de palabras: {lista_de_palabras}")

    # 4. El contador (Usando un bucle 'for')
    for palabra in lista_de_palabras:
        if palabra == palabra_a_buscar:
            contador += 1 # Sumamos 1 al contador

# 5. Mostramos el resultado final
print("---")
print(f"La palabra '{palabra_a_buscar}' apareció {contador} veces.")