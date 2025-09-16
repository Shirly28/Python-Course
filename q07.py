import csv

file = "targil1/names calles.csv"

data = {}

with open(file, newline='', encoding='latin1') as csvfile:
    reader = csv.DictReader(csvfile)
    for row in reader:
        key = row['street_name']
        if key in data:
            data[key] += 1
        else:
            data[key] = 1

sorted_data = sorted(data.items(), key=lambda x: x[1], reverse=True)

top_10 = sorted_data[:10]

print("Top 10 most common street names:")
for name, count in top_10:
    print(f"Street: {name}, Count: {count}")
