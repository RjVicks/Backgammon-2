import player
import board as bd
import random_agent
import simple_heuristic_agent

def play_game():
    board_set_up_file_name = r"code#2\board_set_up.txt" 
    setup = True
    board = bd.Board(setup, board_set_up_file_name, print_board=True)

    player_1 = player.Player("Yellow", board)
    player_2 = simple_heuristic_agent.Simple_Heruisitc_Agent("Purple", board)
    is_game_finished = False

    while not is_game_finished:
        is_game_finished = player_1.take_turn()
        if is_game_finished:
            print("Game Over. Yellow Wins")
            return "Yellow Wins"
        is_game_finished = player_2.take_turn()
        if is_game_finished:
            print("Game Over. Purple Wins")
            return "Purple Wins"
        


play_game()
        