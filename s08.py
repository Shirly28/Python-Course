import sys

class Person:
    def __init__(self, first, last):
        if len(first) < 2 or len(last) < 2:
            raise ValueError("Names must have at least 2 characters.")
        self.first = first
        self.last = last

    def __repr__(self):
        return f"{self.first} {self.last}"

def read_people_from_file(filename):
    people = []
    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split()
            if len(parts) >= 2:
                first = parts[0]
                last = parts[1]
                try:
                    person = Person(first, last)
                    people.append(person)
                except ValueError as e:
                    print(f"Invalid name: {e}")
    return people

def sort_people(people, key):
    if key == "first":
        return sorted(people, key=lambda p: p.first)
    elif key == "last":
        return sorted(people, key=lambda p: p.last)
    else:
        raise ValueError("Sort key must be 'first' or 'last'")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Please provide a filename.")
        sys.exit(1)

    filename = sys.argv[1]
    people = read_people_from_file(filename)

    print("Sorted by first name:")
    for person in sort_people(people, "first"):
        print(person)

    print("\nSorted by last name:")
    for person in sort_people(people, "last"):
        print(person)
