import unittest
import board as bd
import player
import game

class TestGame(unittest.TestCase):

    def test_has_won_yellow(self):
        config_file_string = r"C:\Users\rober\Desktop\Ultra-Filesystem\Academic\Computer Science\Programming Languages\Python\Backgammon#2\code#2\board_test_has_won_yellow.txt"
        setup = True
        board = bd.Board(setup, config_file_string)
        self.player_1 = player.Player("Yellow", board)
        self.player_2 = player.Player("Purple", board)
        self.assertTrue(self.player_1.has_won())

    def test_game_over(self):
        config_file_string = r"code#2\board_test_has_won_yellow.txt"
        setup = True
        board = bd.Board(setup, config_file_string)
        player_1 = player.Player("Yellow", board)
        player_2 = player.Player("Purple", board)
        self.assertTrue(game.play_game(player_1, player_2))

if __name__== '__main__':
    unittest.main()