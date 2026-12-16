board = [
    ["r", "n", "b", "k", "q", "b", "n", "r"],
    ["p", "p", "p", "p", "p", "p", "p", "p"],
    [".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "."],
    ["P", "P", "P", "P", "P", "P", "P", "P"],
    ["R", "N", "B", "Q", "K", "B", "N", "R"],
]

def print_board():
     for i in range(8):                      #prints board once
        for j in range(8):
            print(board[i][j], end = "  ")
        print ()
     print("= = = = = = = = = = = =")

def select_piece():                                                #selects piece, prints cords
    x = int(input("x: "))
    y = int (input("y: "))
    if 1 <= x <= 8 and 1 <= y <= 8:
        row = 8 - y
        col = x - 1
        print("Selected Piece: ",board[row][col])
        print ("Piece Location: ", x, ",", y)
        return [row, col]

def move_piece(selected_piece):
    x = int(input("Target X: "))
    y = int (input("Target Y: "))
    if 1 <= x <= 8 and 1 <= y <= 8:
        old_row, old_col = selected_piece[0], selected_piece[1]
        row = 8 - y
        col = x - 1
        piece_name = board[old_row][old_col]
        board[row][col] = piece_name
        board[old_row][old_col] = "."
        selected_piece[0] = row
        selected_piece[1] = col
        print("Moved Piece: ",piece_name)
