from manip_board import move_piece, print_board, select_piece

game_over = False

while game_over == False:
    
    print_board()

    selected_piece = select_piece()

    moved_piece = move_piece(selected_piece)

    print("Moved Piece: ",moved_piece)