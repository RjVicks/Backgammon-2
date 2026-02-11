""" The data structure for a board.
The board has 28 points. Points 0 and 25 are reserved for each the yellow and purple player's off-board respectively.
Points 26 and 27 are reserved for each player's bar position.
"""

class Board:

    def __init__(self):
        self.points = [["empty", 0] for x in range(26)]
        self.bar = [["yellow", 0], ["purple", 0]]
        self.set_up_board()

    def set_up_board(self):
        self.set_point("yellow", 6, 5)
        self.set_point("yellow", 13, 5)
        self.set_point("purple", 12, 5)
        self.set_point("purple", 19, 5)
        self.set_point("yellow", 8, 3)
        self.set_point("purple", 17, 3)
        self.set_point("yellow", 24, 2)
        self.set_point("purple", 1, 2)

    def set_point(self, player_colour, point_index, num):
        self.points[point_index] = [player_colour, num]

    def print(self):
        first_six = self.points[1: 7]
        second_six = self.points[7: 13]
        third_six = self.points[13: 19]
        fourth_six = self.points[19: 25]
        print(fourth_six)
        print(third_six)
        print(second_six[::-1])
        print(first_six[::-1])

        yellow_bar = self.bar[0][1]
        purple_bar = self.bar[1][1]
        print("Yellow bar: ", yellow_bar)
        print("Purple bar: ", purple_bar)

    def add_to_bar(self, player_colour):
        if player_colour == "yellow":
            self.bar[0][1] += 1
        else:
            self.bar[1][1] += 1

    def remove_from_bar(self, player_colour):
        if player_colour == "yellow":
            self.bar[0][1] -= 1
        else:
            self.bar[1][1] -= 1

    def add_to_point(self, player_colour, point_index):
        if player_colour == "yellow":
            self.points[0][1] += 1
        else:
            self.points[1][1] += 1

    def remove_from_point(self, player, point_index):
        if player_colour == "yellow":
            self.points[0][1] -= 1
            if self.points[0][1] == 0:
                self.points[0][0] = "empty"
        else:
            self.points[1][1] -= 1
            if self.points[1][1] == 0:
                self.points[1][0] = "empty"

    def move(self, player_colour, start_point, end_point):  # returns (start_pos, end_pos), is_hit
        start_pos = (start_point, self.points[start_point][1])
        opponent_colour = self.opponent_colour(player_colour)
        is_hit = self.is_blot(opponent_colour, end_point)
        if is_hit:
            self.remove_from_point(opponent_colour, end_point)
            self.add_to_bar(opponent_colour)
        self.remove_from_point(player_colour, start_point)
        self.add_to_point(player_colour, end_point)
        end_pos = (end_point, self.points[end_point][1])

        return start_pos, end_pos, is_hit

    # def enter(self):
        # def bear_off():

    def is_on_bar(self, player_colour):
        if player_colour == "yellow":
            return self.bar[0][1] >= 1
        else:
            return self.bar[1][1] >= 1

    def is_home(self, player_colour):
        count = 0
        if player_colour == "yellow":
            for index in range(1, 7):
                count += self.points[index][1]
        else:
            for index in range(19, 25):
                count += self.points[index][1]

        return count == 15

    def is_blot(self, player_colour, point_index):
        if self.points[point_index][0] == self.opponent_colour(player_colour) and self.points[point_index][0] == 1:
            return True
        else:
            return False

    def is_blocked(self, player_colour, point_index):
        if self.points[point_index][0] == self.opponent_colour(player_colour) and self.points[point_index][0] == 2:
            return True
        else:
            return False
