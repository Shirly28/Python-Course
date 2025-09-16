my_frozenset = frozenset([1, 2, 3])
print("Original frozenset:", my_frozenset)

try:
    my_frozenset.add(4)
except AttributeError as e:
    print("Error when trying to add:", e)

try:
    my_frozenset.remove(2)
except AttributeError as e:
    print("Error when trying to remove:", e)

try:
    my_frozenset[0] = 10
except TypeError as e:
    print("Error when trying to assign by index:", e)
