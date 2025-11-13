# 4. Crea una función que cuente cuántas veces aparece una palabra en un texto.
def count_text(texto,palabra):
    texto = texto.lower()
    palabra = palabra.lower()
    
    palabras = texto.split()
    
    contador = palabras.count(palabra)
    
    return f"aparece {contador}"

print(count_text("El perro corre rápido. El perro es feliz porque el perro juega.","perro"))