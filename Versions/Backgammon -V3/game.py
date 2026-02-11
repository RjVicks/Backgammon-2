import player
import board as bd
import random_agent

def play_game():
    board_set_up_file_name = r"code#2\board_set_up.txt" 
    setup = True
    board = bd.Board(setup, board_set_up_file_name)

    player_1 = random_agent.Random_Agent("Yellow", board)
    player_2 = random_agent.Random_Agent("Purple", board)
    is_game_finished = False

    while not is_game_finished:
        is_game_finished = player_1.take_turn()
        if is_game_finished:
            print("Game Over. Yellow Wins")
            return is_game_finished
        is_game_finished = player_2.take_turn()
        if is_game_finished:
            print("Game Over. Purple Wins")
            return is_game_finished
        