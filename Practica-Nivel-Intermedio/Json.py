# Tienes un diccionario Python. Conviértelo en una cadena de texto JSON. Foco: Usar json.dumps().
# Tienes una cadena de texto JSON. Conviértela de nuevo a un diccionario o lista de Python. Foco: Usar json.loads().
# Guarda el siguiente diccionario de Python en un archivo llamado datos.json. 
# Foco: Usar json.dump() y el parámetro indent para hacerlo legible.

import json

datos_python = {
    "nombre": "Atlas",
    "tipo": "Perro",
    "edad": 5,
    "vacunas": ["rabia", "parvovirus", "moquillo"],
    "propietario": None
}

json_data = json.dumps(datos_python)
print(json_data)

python_data = json.loads(json_data)
print(type(python_data))