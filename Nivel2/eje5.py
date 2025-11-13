# 5. Dado un diccionario con nombres y edades, muestra el nombre de la persona más joven.
def encontrar_joven(edades_dic):
    if not edades_dic:
        return "Diccionario vacio"
    
    joven= min(edades_dic,key=edades_dic.get)
    return joven


personas = {
    "Jose": 20,
    "Anghela" : 21,
    "Angel": 11
}

print(f"El mas joven es {encontrar_joven(personas)}")