import unittest
import board as bd
import player

class TestPlayer(unittest.TestCase):    

    def test_yellow_has_won(self):
        board = bd.Board(False)
        yellow_points = [[0,15]]
        for x in yellow_points:
            board.set_point("Yellow", x[0], x[1])
        board.print()

        player_1 = player.Player("Yellow", board)

        self.assertTrue(player_1.take_turn())

    def test_purple_has_won(self):
        board = bd.Board(False)
        yellow_points = [[12,15]]
        for x in yellow_points:
            board.set_point("Yellow", x[0], x[1])
        purple_points = [[25,15]]
        for x in purple_points:
            board.set_point("Purple", x[0], x[1])
        board.print()

        player_1 = player.Player("Yellow", board)
        player_2 = player.Player("Purple", board)

        self.assertTrue(player_2.take_turn())

if __name__== '__main__':
    unittest.main()