def print_multiplication_table(rows, columns):
    for r in rows:
        row_values = []
        for c in columns:
            row_values.append(str(r * c))
        print(" | ".join(row_values))

# Example usage:
rows = [1, 2, 3]
columns = [4, 5, 6]
print_multiplication_table(rows, columns)
