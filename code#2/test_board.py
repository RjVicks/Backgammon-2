

"""board = board.Board(False)
board.add_to_point("Yellow", 24)
board.print()

# test two: test min empty point for yellow
board = board.Board(False)
yellow_points = [[1,5], [2,5], [3,5]]
for x in yellow_points:
    board.set_point("Yellow", x[0], x[1])

min_empty_point = board.get_min_empty_point("Yellow")
print(min_empty_point)

#test three: test min empty point for purple
purple_points = [[22,5], [23,5], [24,5]]
for x in purple_points:
    board.set_point("Purple", x[0], x[1])

min_empty_point = board.get_min_empty_point("Purple")
print(min_empty_point)
"""

import unittest
import board as bd

class TestBoard(unittest.TestCase):

    def test_get_home_points_yellow(self):
        board = bd.Board()
        self.assertEqual(board.get_home_points("Yellow"), [["Purple", 2], ["Empty", 0], ["Empty", 0], ["Empty", 0], ["Empty", 0], ["Yellow", 5]])
    
    def test_get_home_points_purple(self):
        board = bd.Board()
        self.assertEqual(board.get_home_points("Purple"), [["Purple", 5], ["Empty", 0], ["Empty", 0], ["Empty", 0], ["Empty", 0], ["Yellow", 2]])

    def test_min_empty_point_yellow1(self):
        board = bd.Board(False)
        yellow_points = [[1,5], [2,5], [3,5]]
        for x in yellow_points:
            board.set_point("Yellow", x[0], x[1])
        min_empty_point = board.get_min_empty_point("Yellow")
        self.assertEqual(min_empty_point, 4)

    def test_min_empty_point_yellow2(self):
        board = bd.Board(False)
        yellow_points = [[1,5], [2,5], [5,5]]
        for x in yellow_points:
            board.set_point("Yellow", x[0], x[1])
        min_empty_point = board.get_min_empty_point("Yellow")
        self.assertEqual(min_empty_point, 6)

    def test_min_empty_point_yellow3(self):
        board = bd.Board(False)
        yellow_points = [[1,5], [2,5]]
        for x in yellow_points:
            board.set_point("Yellow", x[0], x[1])
        board.set_point("Purple", 3, 1)
        min_empty_point = board.get_min_empty_point("Yellow")
        self.assertEqual(min_empty_point, 3)

    def test_get_valid_moves_for_bear_off_yellow1(self):
        board = bd.Board(False)
        yellow_points = [[1,5], [2,5]]
        for x in yellow_points:
            board.set_point("Yellow", x[0], x[1])
        board.set_point("Purple", 3, 1)
        min_empty_point = board.get_min_empty_point("Yellow")
        valid_moves_for_bear_off = board.get_valid_start_points_for_bear_off("Yellow", min_empty_point)
        self.assertEqual(min_empty_point, 3)
        self.assertEqual(sorted(valid_moves_for_bear_off), [1,2,3,4,5,6])

    def test_min_empty_point_yellow(self):
        board = bd.Board(False)
        yellow_points = [[1,5], [2,5], [6,5]]
        for x in yellow_points:
            board.set_point("Yellow", x[0], x[1])
        min_empty_point = board.get_min_empty_point("Yellow")
        self.assertEqual(min_empty_point, False)

    def test_min_empty_point_purple1(self):
        board = bd.Board(False)
        purple_points = [[22,5], [23,5], [24,5]]
        for x in purple_points:
            board.set_point("Purple", x[0], x[1])

        min_empty_point = board.get_min_empty_point("Purple")
        self.assertEqual(min_empty_point, 21)

    def test_is_valid_moves_from_bar_false(self):
        board = bd.Board(False)
        purple_points = [[19,2], [20,2], [21,2], [22,2], [23,2], [24,2]]
        for x in purple_points:
            board.set_point("Purple", x[0], x[1])

        valid_dice = [1, 2]

        self.assertFalse(board.is_valid_moves_from_bar("Yellow", valid_dice))

    def test_is_valid_moves_from_bar_false2(self):
        board = bd.Board(False)
        purple_points = [[19,2], [23,2], [24,2]]
        for x in purple_points:
            board.set_point("Purple", x[0], x[1])

        valid_dice = [1, 2]

        self.assertFalse(board.is_valid_moves_from_bar("Yellow", valid_dice))
    
    def test_is_valid_moves_from_bar_true1(self):
        board = bd.Board(False)
        purple_points = [[19,2], [23,2], [24,2]]
        for x in purple_points:
            board.set_point("Purple", x[0], x[1])
        board.print()

        valid_dice = [4, 5]

        self.assertTrue(board.is_valid_moves_from_bar("Yellow", valid_dice))

    def test_is_valid_moves_from_bar_true2(self):
        board = bd.Board(False)
        purple_points = [[19,2], [23,2], [24,2]]
        for x in purple_points:
            board.set_point("Purple", x[0], x[1])
        board.print()

        valid_dice = [4, 5]

        self.assertTrue(board.is_valid_moves_from_bar("Yellow", valid_dice))

    def test_is_valid_moves_standard_yellow(self):
        board = bd.Board(False)
        purple_points = [[13,2], [14,2], [15,2], [16,2], [17,2], [18,2]]
        yellow_points = [[19,2]]
        for x in purple_points:
            board.set_point("Purple", x[0], x[1])
        for x in yellow_points:
            board.set_point("Yellow", x[0], x[1])
        board.print()

        valid_dice = [4, 5]

        self.assertFalse(board.is_valid_moves_standard("Yellow", valid_dice))
    
    def test_is_valid_moves_standard_yellow2(self):
        board = bd.Board(False)
        purple_points = [[13,2], [14,2], [16,2], [17,2], [18,2]]
        yellow_points = [[19,2]]
        for x in purple_points:
            board.set_point("Purple", x[0], x[1])
        for x in yellow_points:
            board.set_point("Yellow", x[0], x[1])
        board.print()

        valid_dice = [4, 5]

        self.assertTrue(board.is_valid_moves_standard("Yellow", valid_dice))

    def test_is_valid_moves_standard_purple(self):
        board = bd.Board(False)
        yellow_points = [[13,2], [14,2], [15,2], [16,2], [17,2], [18,2]]
        purple_points = [[12,2]]
        
        for x in purple_points:
            board.set_point("Purple", x[0], x[1])
        for x in yellow_points:
            board.set_point("Yellow", x[0], x[1])
        board.print()

        valid_dice = [4, 5]

        self.assertFalse(board.is_valid_moves_standard("Purple", valid_dice))


    def test_is_valid_moves_standard_purple2(self):
        board = bd.Board(False)
        yellow_points = [[13,2], [14,2], [15,2], [17,2], [18,2]]
        purple_points = [[12,2]]
        
        for x in purple_points:
            board.set_point("Purple", x[0], x[1])
        for x in yellow_points:
            board.set_point("Yellow", x[0], x[1])
        board.print()

        valid_dice = [4, 5]

        self.assertTrue(board.is_valid_moves_standard("Purple", valid_dice))

    def test_min_empty_point_range(self):
        board = bd.Board(False)
        yellow_points = [[0,15]]
        purple_points = [[20,2], [25, 13]]
        
        for x in purple_points:
            board.set_point("Purple", x[0], x[1])
        for x in yellow_points:
            board.set_point("Yellow", x[0], x[1])
        board.print()

        chosen_start_point = 19
        min_empty_point_range  = board.get_min_empty_point_range("Purple")

        self.assertTrue(chosen_start_point in min_empty_point_range)

    def test_has_won_yellow(self):
        board = bd.Board(False)
        yellow_points = [[0,15]]
        for x in yellow_points:
            board.set_point("Yellow", x[0], x[1])
        board.print()

        self.assertTrue(board.has_won("Yellow"))

    def test_has_won_purple(self):
        board = bd.Board(False)
        purple_points = [[25,15]]
        for x in purple_points:
            board.set_point("Purple", x[0], x[1])
        board.print()

        self.assertTrue(board.has_won("Purple"))

    def test_valid_start_point_and_end_point_pairs(self):
        board = bd.Board(False)
        yellow_points = [[13,2], [14,2], [15,2], [17,2], [18,2]]
        purple_points = [[12,2]]
        
        for x in purple_points:
            board.set_point("Purple", x[0], x[1])
        for x in yellow_points:
            board.set_point("Yellow", x[0], x[1])
        board.print()

        valid_dice = [4, 5]
        start_and_end_point_pairs = board.get_valid_start_point_and_end_point_pairs_standard_move("Purple", valid_dice)
        expected_start_and_end_point_pair = [(12,16)]

        self.assertEqual(start_and_end_point_pairs, expected_start_and_end_point_pair)

    def test_get_valid_start_point_and_end_point_pair_home_move(self):
        board = bd.Board(False)
        yellow_points = [[0,15]]
        purple_points = [[20,2], [25, 13]]
        
        for x in purple_points:
            board.set_point("Purple", x[0], x[1])
        for x in yellow_points:
            board.set_point("Yellow", x[0], x[1])
        board.print()

        valid_dice = [6]
        valid_start_and_end_points = board.get_valid_start_point_and_end_point_pair_home_move("Purple", valid_dice)
        true_valid_start_and_end_points = [(20, 25)]
        self.assertTrue(valid_start_and_end_points, true_valid_start_and_end_points)

    def test_get_valid_start_point_and_end_point_pair_home_move2(self):
        board = bd.Board(False)
        yellow_points = [[0,15]]
        purple_points = [[20,2], [21,2], [25, 11]]
        
        for x in purple_points:
            board.set_point("Purple", x[0], x[1])
        for x in yellow_points:
            board.set_point("Yellow", x[0], x[1])
        board.print()

        valid_dice = [6]
        valid_start_and_end_points = board.get_valid_start_point_and_end_point_pair_home_move("Purple", valid_dice)
        true_valid_start_and_end_points = [(20, 25)]

        min_empty_point = board.get_min_empty_point("Purple")
        self.assertTrue(min_empty_point, 19)
        self.assertTrue(valid_start_and_end_points, true_valid_start_and_end_points)

    def test_get_valid_start_point_and_end_point_pair_home_move3(self):
        board = bd.Board(False)
        yellow_points = [[0,15]]
        purple_points = [[20,2], [21,2], [25, 11]]
        
        for x in purple_points:
            board.set_point("Purple", x[0], x[1])
        for x in yellow_points:
            board.set_point("Yellow", x[0], x[1])
        board.print()

        valid_dice = [1,6]
        valid_start_and_end_points = board.get_valid_start_point_and_end_point_pair_home_move("Purple", valid_dice)
        true_valid_start_and_end_points = [(20, 25), (20,21),(21,22)]
        self.assertTrue(valid_start_and_end_points, true_valid_start_and_end_points)

    def test_get_valid_start_point_and_end_point_pair_home_move4(self):
        board = bd.Board(False)
        yellow_points = [[1,9], [0,6]]
        purple_points = [[24,5], [25,10]]
        
        for x in purple_points:
            board.set_point("Purple", x[0], x[1])
        for x in yellow_points:
            board.set_point("Yellow", x[0], x[1])
        board.print()

        valid_dice = [1,6]
        self.assertTrue(board.is_home("Purple"))
        self.assertTrue(board.is_valid_moves_home("Purple", valid_dice))


if __name__== '__main__':
    unittest.main()