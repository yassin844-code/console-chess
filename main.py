from manip_board import move_piece, print_board, select_piece

def get_coords(prompt):
    while True:
        x = int(input(f"{prompt}Select X (1-8): "))
        y = int(input(f"{prompt}Select Y (1-8): "))
        if 1 <= x <= 8 and 1 <= y <= 8:
            return 8 - y, x - 1
        print("Out of bounds")


while True:
    
    print_board()

    sel_row, sel_col = get_coords("Select Piece, ")
    piece_name = select_piece(sel_row, sel_col)
    print("Selected Piece: ", piece_name)

    if piece_name == "P":
        

    tar_row, tar_col = get_coords("Target Piece, ")
    target_piece = move_piece(sel_row, sel_col, tar_row, tar_col)
    print("Moved ", target_piece)