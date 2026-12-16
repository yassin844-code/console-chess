from manip_board import move_piece, print_board

piece_loc = [7, 0]

game_over = False

while game_over == False:

    x_cord = piece_loc[1] + 1           #transforms location into readable coordinates
    y_cord = 8 - piece_loc[0]

    print ("Piece Location: ", x_cord, ",", y_cord)
    
    print_board()

    move_piece(piece_loc)
