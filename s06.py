class SkipIterator:
    def __init__(self, data_list, k):
        self.data_list = data_list
        self.k = k
        self.current_index = k - 1  

    def __iter__(self):
        return self

    def __next__(self):
        if self.current_index >= len(self.data_list):
            raise StopIteration 
        value = self.data_list[self.current_index]
        self.current_index += self.k  
        return value

natural_numbers = [i for i in range(1, 50)]
for num in SkipIterator(natural_numbers, 5):
    print(num, end=",")
print()
