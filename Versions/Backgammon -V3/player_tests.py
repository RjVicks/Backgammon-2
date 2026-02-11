import player
import board


board = board.Board(False)
yellow_points = [[6,5]]
for x in yellow_points:
    board.set_point("Yellow", x[0], x[1])
purple_points = [[10,15]]
for x in purple_points:
    board.set_point("Purple", x[0], x[1])

board.print()

p1 = player.Player("Yellow", board)
p1.dice.choose_dice() # choose any dice 1,1 for example.
p1.get_and_check_start_point() # enter invalid inputs 's' and 12. Followed by valid input 6.
p1.get_and_check_end_point() # enter invalid end points 's'and 15. Followed by valid input 5.