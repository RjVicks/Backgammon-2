""" The data structure for a board.
The board has 28 points. Points 0 and 25 are reserved for each the yellow and Purple player's off-board respectively.
Points 26 and 27 are reserved for each player's bar position.
"""

class Board:

    def __init__(self, setup=True, config_file=False, print_board=True):
        self.points = [["Empty", 0] for x in range(26)]
        self.bar = [["Yellow", 0], ["Purple", 0]]
        self.print_board = print_board
        if setup:
            self.set_up_board(config_file)

    def set_up_board(self, config_file=False):
        if config_file:
            file = open(config_file, "r")
            while True:
                line = file.readline()
                if not line:
                    break
                line_paramaters = line.split(',')
                self.set_point(str(line_paramaters[0]), int(line_paramaters[1]), int(line_paramaters[2]))
            file.close()
        else:
            self.set_point("Yellow", 6, 5)
            self.set_point("Yellow", 13, 5)
            self.set_point("Purple", 12, 5)
            self.set_point("Purple", 19, 5)
            self.set_point("Yellow", 8, 3)
            self.set_point("Purple", 17, 3)
            self.set_point("Yellow", 24, 2)
            self.set_point("Purple", 1, 2)

    def set_point(self, player_colour, point_index, num):
        self.points[point_index] = [player_colour, num]

    def print(self):
        if not self.print_board:
            return

        first_six = self.points[1: 7]
        second_six = self.points[7: 13]
        third_six = self.points[13: 19]
        fourth_six = self.points[19: 25]

        print("The Board is:")
        print("| ", end='')
        for i,x in enumerate(third_six):
            print(str(i+ 13) + ": "  + str(x[0]) + ", " + str(x[1]) + " | ", end='')

        print("~~~~|~~~~ ", end='')
        print("| ", end='')
        for i,x in enumerate(fourth_six):
            if i == 5:
                print(str(i + 19) + ": "  + str(x[0]) + ", " + str(x[1]) + " | ")
            else:
                print(str(i + 19) + ": "  + str(x[0]) + ", " + str(x[1]) + " | ", end='')
        
        

        #code for improved 
        for i in range(1,7):
            line = (" " * 10)
            for point_index in range(13,25):
                if i <= self.points[point_index][1]:
                    if self.points[point_index][1] >= 6 and i == 6:
                        line = line + "+"
                    elif self.points[point_index][0] == "Yellow":
                        line = line + "X"
                    elif self.points[point_index][0] == "Purple":
                        line = line + "O"
                    else:
                        line = line + (" ")
                else:
                    line = line + " "
                
                if point_index == 18:
                    padding = " " * 27
                elif point_index == 24:
                    padding = " " * 1
                else:
                    padding = " " * 14
                line = line + padding
            print(line)

        print("\n" * 3)
        yellow_bar = self.bar[0][1]
        purple_bar = self.bar[1][1]
        print(" " * 96 + "Y :", yellow_bar)
        print(" " * 96 + "P :" , purple_bar)
        print("\n" * 3)

        print("\n")
        for i in range(6, 0, -1):
            line = (" " * 10)
            for point_index in range(12, 0, -1):
                if i <= self.points[point_index][1]:
                    if self.points[point_index][1] >= 6 and i == 6:
                        line = line + "+"
                    elif self.points[point_index][0] == "Yellow":
                        line = line + "X"
                    elif self.points[point_index][0] == "Purple":
                        line = line + "O"
                    else:
                        line = line + (" ")
                else:
                    line = line + " "
                
                if point_index == 7:
                    padding = " " * 27
                elif point_index == 1:
                    padding = " " * 1
                else:
                    padding = " " * 14
                line = line + padding
            print(line)

        print("| ", end='')
        for i,x in enumerate(second_six):
            if i + 7 < 10:
                print(str(12 - i) + ": "  + str(second_six[5 - i][0]) + ", " + str(second_six[5 - i][1]) + " | ", end='')
            else:
                print("0" + str(12 - i) + ": "  + str(second_six[5 - i][0]) + ", " + str(second_six[5 - i][1]) + " | ", end='')
        print("~~~~|~~~~ ", end='')
        print("| ", end='')
        for i,x in enumerate(first_six):
            print("0" + str(6 - i) + ": "  + str(first_six[5 - i][0]) + ", " + str(first_six[5 - i][1]) + " | ", end='')
        
        
        print("\n\nYellow Home: {}".format(self.points[0][1]), end='')
        print(" | Purple Home: {}".format(self.points[25][1]))

        print("-" * 199)

    def move(self, player_colour, start_point, end_point):
        if player_colour == "Yellow" and end_point == 0:
            assert self.is_home("Yellow")
            self.remove_from_point(player_colour, start_point)
            self.add_to_point(player_colour, end_point)
        elif player_colour == "Purple" and end_point == 25:
            assert self.is_home("Purple") 
            self.remove_from_point(player_colour, start_point)
            self.add_to_point(player_colour, end_point)
        else:
            opponent_colour = self.opponent_colour(player_colour)
            is_hit = self.is_blot(player_colour, end_point)
            if is_hit:
                self.remove_from_point(opponent_colour, end_point)
                self.add_to_bar(opponent_colour)
            self.remove_from_point(player_colour, start_point)
            self.add_to_point(player_colour, end_point)
    
    def enter(self, player_colour, end_point):
        opponent_colour = self.opponent_colour(player_colour)
        is_hit = self.is_blot(player_colour, end_point)
        if is_hit:
            self.remove_from_point(opponent_colour, end_point)
            self.add_to_bar(opponent_colour)
        self.remove_from_bar(player_colour)
        self.add_to_point(player_colour, end_point)
       
    def add_to_point(self, player_colour, point_index):
        if self.points[point_index][0] == "Empty":
            self.points[point_index][0] = player_colour
            self.points[point_index][1] += 1
        else:
            self.points[point_index][1] += 1

    def remove_from_point(self, player_colour, point_index):
        if self.points[point_index][0] == "Yellow":
            self.points[point_index][1] -= 1
            if self.points[point_index][1] == 0:
                self.points[point_index][0] = "Empty"
        elif self.points[point_index][0] == "Purple":
            self.points[point_index][1] -= 1
            if self.points[point_index][1] == 0:
                self.points[point_index][0] = "Empty"
        else:
            pass

    def add_to_bar(self, player_colour):
        if player_colour == "Yellow":
            self.bar[0][1] += 1
        else:
            self.bar[1][1] += 1

    def remove_from_bar(self, player_colour):
        if player_colour == "Yellow":
            self.bar[0][1] -= 1
        else:
            self.bar[1][1] -= 1

    def opponent_colour(self, player_colour):
        if player_colour == "Yellow": return "Purple"
        else: return "Yellow"

    def is_on_bar(self, player_colour):
        if player_colour == "Yellow":
            return self.bar[0][1] >= 1
        else:
            return self.bar[1][1] >= 1
        
    def get_valid_start_points_for_bear_off(self, player_colour, min_empty_point):
        if not min_empty_point:
            if player_colour == "Yellow":
                valid_start_points = []
                for x in range(1, 7):
                    if self.points[x][0] == "Yellow":
                        valid_start_points.append(x)
            else:
                valid_start_points = []
                for x in range(19, 25):
                    if self.points[x][0] == "Purple":
                        valid_start_points.append(x)
        else: #min empty point is true
            if player_colour == "Yellow":
                valid_start_points = [x for x in range(min_empty_point, 7)]
                for x in range(1, min_empty_point):
                    if self.points[x][0] == "Yellow":
                        valid_start_points.append(x)
            else:
                valid_start_points = [x for x in range(19, min_empty_point+1)]
                for x in range(min_empty_point+1, 25):
                    if self.points[x][0] == "Purple":
                        valid_start_points.append(x)

        return valid_start_points
        
    def get_min_empty_point(self, player_colour):
        min_empty_point = False
        if player_colour == "Yellow":
            if self.points[6][0] == "Yellow":
                    return False
            found = False
            for i in reversed(range(1,7)):
                if (self.is_blot("Purple", i) or self.points[i-1][0] == "Yellow") and not found:
                    min_empty_point = i
                    found = True
        else:
            if self.points[19][0] == "Purple":
                    return False
            found = False
            for i in range(19,25):
                if (self.points[i+1][0] == "Purple") and not found:
                    min_empty_point = i
                    found = True
        return min_empty_point
    
    def get_min_empty_point_range(self, player_colour):
        min_empty_point = self.get_min_empty_point(player_colour)
        if player_colour == "Yellow":
            return [x for x in range(min_empty_point, 7, 1)]
        else:
            return [x for x in range(min_empty_point, 18, -1)]
    
    def get_home_points(self, player_colour):
        if player_colour == "Purple":
            return self.points[19:25]
        else:
            return self.points[1:7]

    def is_home(self, player_colour):
        count = 0
        if player_colour == "Yellow":
            for index in range(0, 7):
                if self.is_players(index, player_colour):
                    count += self.points[index][1]
        else:
            for index in range(19, 26):
                if self.is_players(index, player_colour):
                    count += self.points[index][1]

        return count == 15

    def is_blot(self, player_colour, point_index):
        if self.points[point_index][0] == self.opponent_colour(player_colour) and self.points[point_index][1] == 1:
            return True
        else:
            return False
        
    def is_players_blot(self, player_colour, point_index):
        if self.points[point_index][0] == player_colour and self.points[point_index][1] == 1:
            return True
        else:
            return False
        
    def is_empty(self, point_index):
        if self.points[point_index][0] == "Empty":
            return True
        else:
            return False
        
    def is_players(self, point_index, player_colour):
        return self.points[point_index][0] == player_colour

    def is_blocked(self, player_colour, point_index):

        if self.points[point_index][0] == self.opponent_colour(player_colour) and self.points[point_index][1] >= 2:
            return True
        else:
            return False
        
    def has_won(self, player_colur):
        if player_colur == "Yellow":
            return self.points[0][1] == 15
        elif player_colur == "Purple":
            return self.points[25][1] == 15
        
    def is_valid_moves_from_bar(self, player_colour, valid_dice):
        available_points_from_dice_roll = []
        if player_colour == "Yellow":
            home_points = [x for x in range(19, 25)]
            for die in valid_dice:
                available_points_from_dice_roll.append(25 - die)
        else:
            home_points = [x for x in range(1,7)]
            for die in valid_dice:
                available_points_from_dice_roll.append(die)

        points_free = []
        for i in home_points:
            if not self.is_blocked(player_colour, i):
                points_free.append(i)

        intersection_points_free_and_dice_roll = list(set(points_free) & set(available_points_from_dice_roll))
        is_intersection_empty = len(intersection_points_free_and_dice_roll) > 0

        return is_intersection_empty
    
    def get_valid_moves_from_bar(self, player_colour, valid_dice):
        available_points_from_dice_roll = []
        if player_colour == "Yellow":
            home_points = [x for x in range(19, 25)]
            for die in valid_dice:
                available_points_from_dice_roll.append(25 - die)
        else:
            home_points = [x for x in range(1,7)]
            for die in valid_dice:
                available_points_from_dice_roll.append(die)

        points_free = []
        for i in home_points:
            if not self.is_blocked(player_colour, i):
                points_free.append(i)

        intersection_points_free_and_dice_roll = list(set(points_free) & set(available_points_from_dice_roll))

        return intersection_points_free_and_dice_roll
    
    def is_valid_moves_standard(self, player_colour, valid_dice):
        available_start_points = []
        for i in range(1,25):
            if self.points[i][0] == player_colour:
                available_start_points.append(i)
        
        available_end_points = []
        for start_point in available_start_points:
            for die in valid_dice:
                if player_colour == "Yellow":
                    potential_end_point = start_point - die
                    if potential_end_point >= 1:
                        if not self.is_blocked(player_colour, potential_end_point):
                            available_end_points.append(potential_end_point)
                else: # purple
                    potential_end_point = start_point + die
                    if potential_end_point <= 24:
                        if not self.is_blocked(player_colour, potential_end_point):
                            available_end_points.append(potential_end_point)
                    

        return len(available_end_points) > 0
    
    def is_valid_moves_home(self, player_colour, valid_dice):
        return len(self.get_valid_start_point_and_end_point_pair_home_move(player_colour, valid_dice)) > 0
    
    
    def get_valid_start_points(self, player_colour):
        available_start_points = []
        for i in range(1,25):
            if self.points[i][0] == player_colour:
                available_start_points.append(i)

        return available_start_points
    
    def get_valid_end_points(self, player_colour, valid_dice):
        available_start_points = []
        for i in range(1,25):
            if self.points[i][0] == player_colour:
                available_start_points.append(i)
        
        available_end_points = []
        for start_point in available_start_points:
            for die in valid_dice:
                if player_colour == "Yellow":
                    potential_end_point = start_point - die
                    if potential_end_point > -1:
                        if not self.is_blocked(player_colour, potential_end_point):
                            available_end_points.append(potential_end_point)
                    else: # potetial end point <= -1
                        potential_end_point = 0
                        available_end_points.append(potential_end_point)
                else: # purple
                    potential_end_point = start_point + die
                    if potential_end_point < 26:
                        if not self.is_blocked(player_colour, potential_end_point):
                            available_end_points.append(potential_end_point)
                    else: #potential end point >= 26
                        potential_end_point = 25
                        available_end_points.append(potential_end_point)

        return available_end_points
    
    def get_valid_start_point_and_end_point_pairs_standard_move(self, player_colour, valid_dice):
        available_start_points = []
        for i in range(1,25):
            if self.points[i][0] == player_colour:
                available_start_points.append(i)
        
        available_start_and_end_point_pairs = []
        for start_point in available_start_points:
            for die in valid_dice:
                if player_colour == "Yellow":
                    potential_end_point = start_point - die
                    if potential_end_point >= 1:
                        if not self.is_blocked(player_colour, potential_end_point):
                            start_and_end_point_pair = (start_point, potential_end_point)
                            available_start_and_end_point_pairs.append(start_and_end_point_pair)
                else: # purple
                    potential_end_point = start_point + die
                    if potential_end_point <= 24:
                        if not self.is_blocked(player_colour, potential_end_point):
                            start_and_end_point_pair = (start_point, potential_end_point)
                            available_start_and_end_point_pairs.append(start_and_end_point_pair)

        return available_start_and_end_point_pairs
    

    def get_valid_start_point_and_end_point_pair_home_move(self, player_colour, valid_dice):
        min_empty_point = self.get_min_empty_point(player_colour)


        available_start_points = []
        for i in range(1,25):
            if self.points[i][0] == player_colour:
                available_start_points.append(i)

    
        available_start_and_end_point_pairs = []
        for start_point in available_start_points:
            for die in valid_dice:
                if player_colour == "Yellow":
                    potential_end_point = start_point - die
                    if potential_end_point > -1:
                        if not self.is_blocked(player_colour, potential_end_point):
                            start_and_end_point_pair = (start_point, potential_end_point)
                            available_start_and_end_point_pairs.append(start_and_end_point_pair)
                    else: # potetial end point <= -1
                        potential_end_point = 0
                        start_and_end_point_pair = (start_point, potential_end_point)
                        if self.is_home(player_colour) and start_point == min_empty_point - 1:
                            available_start_and_end_point_pairs.append(start_and_end_point_pair)
                else: # purple
                    potential_end_point = start_point + die
                    if potential_end_point < 26:
                        if not self.is_blocked(player_colour, potential_end_point):
                            start_and_end_point_pair = (start_point, potential_end_point)
                            available_start_and_end_point_pairs.append(start_and_end_point_pair)
                    else: #potential end point >= 26
                        potential_end_point = 25
                        start_and_end_point_pair = (start_point, potential_end_point)
                        if self.is_home(player_colour) and start_point == min_empty_point + 1:
                            available_start_and_end_point_pairs.append(start_and_end_point_pair)

        

        return available_start_and_end_point_pairs