# 2. Crea una función que reciba dos listas y devuelva los elementos que tienen en común.
def two_list(list1,list2):
    return list(set(list1) & set(list2))

print(two_list([1,2,3,4,5,6],[2,4,6,8,10]))