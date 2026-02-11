def set_up_board(gui, board, yellow_player, purple_player):
    board.set_point(yellow_player, 5, 5)
    set_points_on_gui(gui, yellow_player, 5, 5)
    board.set_point(yellow_player, 7, 3)
    set_points_on_gui(gui, yellow_player, 7, 3)
    board.set_point(yellow_player, 12, 5)
    set_points_on_gui(gui, yellow_player, 12, 5)
    board.set_point(yellow_player, 23, 2)
    set_points_on_gui(gui, yellow_player, 23, 2)

    board.set_point(purple_player, 18, 5)
    set_points_on_gui(gui, purple_player, 18, 5)
    board.set_point(purple_player, 16, 3)
    set_points_on_gui(gui, purple_player, 16, 3)
    board.set_point(purple_player, 11, 5)
    set_points_on_gui(gui, purple_player, 11, 5)
    board.set_point(purple_player, 0, 2)
    set_points_on_gui(gui, purple_player, 0, 2)


def set_points_on_gui(gui, player_colour, point_index, num_checkers):
    for checker_height in range(num_checkers):
        set_point_on_gui(gui, player_colour, point_index+1, checker_height+1)


def set_point_on_gui(gui, player_colour, point_index, height):
    position = point_index, height
    gui.place(player_colour, position)
