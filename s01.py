my_set = {1, 2, 3}
print("Original set:", my_set)

my_set.add(4)
print("After adding 4:", my_set)

my_set.remove(2)
print("After removing 2:", my_set)

try:
    my_set[0] = 10
except TypeError as e:
    print("Error:", e)
