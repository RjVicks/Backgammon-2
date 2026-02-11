import time
import dice
import random
import player

class TDGammon(player.Player):

    def __init__(self, player_colour, board):
        self.board = board
        self.player_colour = player_colour
        self.dice = dice.Dice()
