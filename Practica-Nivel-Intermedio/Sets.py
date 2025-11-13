# - [ ]  Crea un `set` con números repetidos y elimina los duplicados.
# - [ ]  Añade y elimina elementos con `add()` y `discard()`.

new_set = {1,1,1,2,3,4,5,5}
print(type(new_set))
print(new_set)

new_set.add(9)
new_set.discard(2)
print(new_set)