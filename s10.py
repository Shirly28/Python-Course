class Matrix:
    def __init__(self, rows, columns):
        self.rows = rows
        self.columns = columns
        self.data = [[0 for _ in range(columns)] for _ in range(rows)]

    def __getitem__(self, pos):
        c, r = pos 
        if r < 0 or r >= self.rows or c < 0 or c >= self.columns:
            raise IndexError("Index out of range")
        return self.data[r][c]

    def __setitem__(self, pos, value):
        c, r = pos  
        if r < 0 or r >= self.rows or c < 0 or c >= self.columns:
            raise IndexError("Index out of range")
        self.data[r][c] = value

m = Matrix(3, 4) 
m[1, 2] = 10     
print(m[1, 2])   

