personas = [
    {"name": "Jose", "age": 20},
    {"name": "Daniel", "age": 19},
    {"name": "Anghela", "age": 21}
]

print(min(personas , key= lambda p : p["age"]))