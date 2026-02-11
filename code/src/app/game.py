import player


player_1 = player.Player("yellow")
player_2 = player.Player("purple")

current_player = player_1
is_game_finished = False

while not is_game_finished:
    player_1.take_turn()
