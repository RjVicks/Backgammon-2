import unittest
import board as bd
import player

class TestPlayer(unittest.TestCase):

    def setUp(self):
        config_file_string = r"C:\Users\rober\Desktop\Ultra-Filesystem\Academic\Computer Science\Programming Languages\Python\Backgammon#2\code#2\board_test_min_empty.txt"
        setup = True
        board = bd.Board(setup, config_file_string)
        self.player_1 = player.Player("Yellow", board)
        self.player_2 = player.Player("Purple", board)

    def test_valid_moves_for_bear_off_yellow(self):
        self.assertEqual(self.player_1.board.get_home_points(self.player_1.player_colour), [["Empty", 0], ["Empty", 0], ["Empty", 0], ["Yellow", 5], ["Empty", 0], ["Empty", 0]])
        min_empty_point = self.player_1.board.get_min_empty_point("Yellow")
        valid_moves = self.player_1.board.get_valid_start_points_for_bear_off(self.player_1.player_colour, min_empty_point)
        self.assertEqual(sorted(valid_moves), [4,5,6])
        start_point, end_point = 4, 0
        chosen_die = abs(start_point - end_point)
        self.assertTrue(chosen_die in valid_moves)
        self.player_1.dice.set_dice(5, 6)
        while chosen_die not in self.player_1.dice.get_valid_dice():
            chosen_die += 1
        self.player_1.dice.mark_die_as_used(chosen_die)
        self.assertEqual(self.player_1.dice.get_valid_dice(), [6])
    
    def test_valid_moves_for_bear_off_purple(self):
        self.assertEqual(self.player_2.board.get_home_points(self.player_2.player_colour), [["Empty", 0], ["Purple", 3], ["Empty", 0], ["Empty", 0], ["Purple", 2], ["Empty", 0]])
        min_empty_point = self.player_2.board.get_min_empty_point("Purple")
        valid_moves = self.player_2.board.get_valid_start_points_for_bear_off(self.player_2.player_colour, min_empty_point)
        self.assertEqual(sorted(valid_moves), [19,20,23])
        start_point, end_point = 20, 25
        chosen_die = abs(start_point - end_point)
        self.assertTrue((25 - chosen_die) in valid_moves)
        self.player_2.dice.set_dice(6, 6)
        while chosen_die not in self.player_2.dice.get_valid_dice():
            chosen_die += 1
        self.player_2.dice.mark_die_as_used(chosen_die)
        self.assertEqual(self.player_2.dice.get_valid_dice(), [6,6,6])

    def test_no_valid_moves_for_enter_from_bar_yellow(self):
        board = bd.Board(False)
        purple_points = [[19,2], [20,2], [21,2], [22,2], [23,2], [24,2]]
        for x in purple_points:
            board.set_point("Purple", x[0], x[1])
        board.add_to_bar("Yellow")
        player1 = player.Player("Yellow", board) 
        self.assertFalse(player1.take_turn()) #choose any two dice

    def test_no_valid_moves_for_enter_from_bar_yellow2(self):
        board = bd.Board(False)
        purple_points = [[19,2], [20,2], [21,2], [22,2], [23,2]]
        for x in purple_points:
            board.set_point("Purple", x[0], x[1])
        board.add_to_bar("Yellow")
        player1 = player.Player("Yellow", board)
        self.assertFalse(player1.take_turn()) #choose any dice but 1

    def test_no_valid_moves_for_enter_from_bar_yellow3(self):
        board = bd.Board(False)
        purple_points = [[19,2], [20,2], [21,2], [23,2]]
        for x in purple_points:
            board.set_point("Purple", x[0], x[1])
        board.add_to_bar("Yellow")
        player1 = player.Player("Yellow", board)
        self.assertFalse(player1.take_turn()) #choose any dice but 1 or 3

    def test_valid_moves_for_enter_from_bar_yellow(self):
        board = bd.Board(False)
        purple_points = [[19,2], [20,2], [21,2], [23,2]]
        for x in purple_points:
            board.set_point("Purple", x[0], x[1])
        board.add_to_bar("Yellow")
        player1 = player.Player("Yellow", board)
        self.assertTrue(player1.take_turn()) #choose any dice and a 1 or 3
    

    def test_yellow_has_won(self):
        board = bd.Board(False)
        yellow_points = [[0,15]]
        for x in yellow_points:
            board.set_point("Yellow", x[0], x[1])
        board.print()

        self.assertTrue(board.has_won("Yellow"))


if __name__== '__main__':
    unittest.main()