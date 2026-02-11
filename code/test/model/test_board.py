import unittest
import game_objects.board as bd


class TestBoard(unittest.TestCase):

    def test_set_point(self):
        board = bd.Board()
        point_index = 1
        player_colour = "Purple"
        num_counters = 3
        board.set_point(point_index, player_colour, num_counters)
        self.assertEqual(player_colour, board.points[point_index](0))
