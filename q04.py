numbers = []

print("Enter numbers one by one. To stop, enter a non-numeric value.")

while True:
    line = input("Number: ")

    try:
        num = float(line)
        numbers.append(num)
    except ValueError:
        break

print("Numbers in reverse order (without modifying the original list):")

for num in numbers[::-1]:
    print(num)
