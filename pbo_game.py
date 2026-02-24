class GameObject:
    def __init__(self, symbol, row, col):
        self.symbol = symbol
        self.row = row
        self.col = col

    def print_object(self):
        print(self.symbol, self.row, self.col)


class Grid:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.board = []

        for i in range(rows):
            row = []
            for j in range(cols):
                row.append("-")
            self.board.append(row)

    def display(self):
        for row in self.board:
            print(" ".join(row))

    def place_object(self, obj):
        self.board[obj.row][obj.col] = obj.symbol

    def move_object(self, obj, new_row, new_col):
        if 0 <= new_row < self.rows and 0 <= new_col < self.cols:
            self.board[obj.row][obj.col] = "-"
            
            obj.row = new_row
            obj.col = new_col
            
            self.place_object(obj)
        else:
            print("Gagal: Koordinat di luar batas grid!")


grid = Grid(10, 10)
zilong = GameObject("X", 3, 2)


grid.place_object(zilong)
print("Posisi Awal (3, 2):")
grid.display()

grid.move_object(zilong, 5, 5)
print("\nSetelah Move ke (5, 5):")
grid.display()

print("\nMencoba Move ke (15, 5):")
grid.move_object(zilong, 15, 5)