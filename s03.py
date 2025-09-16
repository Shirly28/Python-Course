my_set = {1, 2, 3}
my_list = [4, 5]

try:
    my_set.add(my_list)
except TypeError as e:
    print("Error:", e)
