board = [
    [".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "."]
]

for i in range(8):
    for j in range(8):
        print(board[i][j], end = "  ")
    print ()

uinput = False

while uinput == False:
    x = int(input("x: "))
    y = int (input("y: "))
    if 1 <= x <= 3 and 1 <= y <= 3:
        row = 3 - y      # y=1 -> row 2 (bottom), y=3 -> row 0 (top)
        col = x - 1      # x=1 -> col 0 (left),   x=3 -> col 2 (right)
        board[row][col] = "X"
        uinput = True
    else:
        continue

for i in range(3):
    for j in range(3):
        print(board[i][j], end = " ")
    print ()