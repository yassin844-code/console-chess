board = [
    [".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "."],
    [".", ".", ".", ".", ".", ".", ".", "."],
    ["X", ".", ".", ".", ".", ".", ".", "."],
]

def print_board():
     for i in range(8):                      #prints board once
        for j in range(8):
            print(board[i][j], end = "  ")
        print ()
     print("= = = = = = = = = = = =")

def move_piece(piece_loc):
    uinput = False

    while uinput == False:                  #user inputs coords for piece
        x = int(input("x: "))
        y = int (input("y: "))
        if 1 <= x <= 8 and 1 <= y <= 8:                                #change old position to .
            old_row, old_col = piece_loc[0], piece_loc[1]
            board[old_row][old_col] = "."
            
            new_row = 8 - y                                            #move to new position
            new_col = x - 1
            board[new_row][new_col] = "X"

            piece_loc[0] = new_row                                      #update piece location
            piece_loc[1] = new_col
            break