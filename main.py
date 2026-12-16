from manip_board import move_piece, print_board, select_piece

piece_loc = [7, 0]

game_over = False

while game_over == False:
    
    print_board()

    selected_piece = select_piece()
    
    move_piece(selected_piece)