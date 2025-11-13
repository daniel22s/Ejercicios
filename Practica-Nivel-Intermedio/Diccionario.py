# - [ ]  Crea un diccionario con `{"name": "Jose", "age": 20}`
# - [ ]  Añade otra persona.
# - [ ]  Muestra solo los nombres o solo las edades con `.values()` y `.keys()`.

dic_persona = {
    "name" : "Jose",
    "age" : 20
}

new_dic_persona = {
    "name" : "Anghela",
    "age" : 21
}

lista_de_personas = [ dic_persona]

lista_de_personas.append(new_dic_persona)

print(lista_de_personas)

print(dic_persona.keys())
print(dic_persona.values())

