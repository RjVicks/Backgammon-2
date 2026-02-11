import random
import board
import gui


class Player:

    def __init__(self, player_colour):
        self.player_colour = player_colour
        self.board = board.Board()
        self.ui = gui.Gui(True)

    def take_turn(self):
        move_count = 0
        while not move_count == 2:
            dice_roll = self.roll_dice()  # pair (x,y)
            move = input("You rolled {} {}\nPlease enter a move: ".format(dice_roll[0], dice_roll[1]))
            start_point = int(move[0])
            end_point = int(move[1])
            if self.board.is_on_bar(self.player_colour):
                self.enter(self.player_colour, start_point, end_point)
            elif self.board.is_home(self.player_colour):
                self.bear_off(self.player_colour, start_point, end_point)
            else:
                self.move(start_point, end_point)

    def enter(self, start_point, end_point):
        start_pos, end_pos = self.board.enter(self.player_colour, start_point, end_point)
        self.ui.enter(self.player_colour, self.opposite_player_colour(self.player_colour),
                      start_pos, end_pos, self.board.num_on_bar(self.player_colour))
        return True

    def bear_off(self, start_point):
        start_pos = self.board.bear_off(start_point)
        self.ui.remove(self.player_colour, start_pos)

    def move(self, start_point, end_point):
        start_pos, end_pos, is_hit = self.board.move(self.player_colour, start_point, end_point)
        self.ui.move(self.player_colour, self.opposite_player_colour(self.player_colour),
                     start_pos, end_pos, self.board.num_on_bar(self.player_colour))
        return True

    def roll_dice(self):
        roll_0 = random.randint(1, 6)
        roll_1 = random.randint(1, 6)
        return roll_0, roll_1
