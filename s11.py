def table_operation(list1, list2, operator):
    table = []
    for a in list1:
        row = []
        for b in list2:
            row.append(operator(a, b))
        table.append(row)
    return table

def print_table(table):
    max_width = 0
    for row in table:
        for item in row:
            item_str = str(item)
            if len(item_str) > max_width:
                max_width = len(item_str)

    for row in table:
        for item in row:
            print(str(item).rjust(max_width), end=" ")
        print() 

def multiply(x, y):
    return x * y

list1 = [1, 2, 3]
list2 = [4, 5, 6]

tabla = table_operation(list1, list2, multiply)
print_table(tabla)
