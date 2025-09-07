max_number = None

while True:
    line = input("Enter a number (or any non-number to stop): ")

    try:
        num = float(line)
    except ValueError:
        break

    if (max_number is None) or (num > max_number):
        max_number = num

if max_number is None:
    print("No valid numbers were entered.")
else:
    print("The maximum number entered is:", max_number)

