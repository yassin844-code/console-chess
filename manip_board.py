board = [
    ["r", "n", "b", "q", "k", "b", "n", "r"],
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

def select_piece(sel_row, sel_col):                                                #selects piece, prints cords
        return board[sel_row][sel_col]

def move_piece(sel_row, sel_col, tar_row, tar_col):                         #reads new cords, renames it to the new piece
    piece_name = board[sel_row][sel_col]
    board[tar_row][tar_col] = piece_name
    board[sel_row][sel_col] = "."
    return piece_name
