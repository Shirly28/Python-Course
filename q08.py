from itertools import chain, combinations

def power_set(input_set):
    return list(chain.from_iterable(combinations(input_set, r) for r in range(len(input_set) + 1)))

words = ["apple", "banana", "cherry"]  # lista de palabras escrita directamente

subsets = power_set(words)

for subset in subsets:
    print(list(subset))

