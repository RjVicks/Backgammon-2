""" The data structure for a board.
The board has 26 points. Points 0 and 25 are reserved for each the yellow and purpler player's off-board respectively.
The board also has a bar position for each player, yellow at 0 and purple at 1.

"""


class Board:

    def __init__(self):
        self.points = [["empty", 0] for x in range(26)]
        self.bar = [0, 0]

    def get_point(self, index):
        return self.points[index]

    def set_point(self, index, status, n_counters):
        self.points[index][0] = status
        self.points[index][1] = n_counters

    def set_status(self, index, status):
        self.points[index][0] = status

    def get_status(self, index):
        return self.points[index][0]

    def get_n_counters(self, index):
        return self.points[index][1]

    def set_n_counters(self, index, n_counters):
        self.points[index][1] = n_counters
