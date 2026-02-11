import time
import dice
import random
import player

class Simple_Heruisitc_Agent(player.Player):

    def __init__(self, player_colour, board):
        self.board = board
        self.player_colour = player_colour
        self.dice = dice.Dice()

    
    def move_standard(self):
        valid_start_and_end_point_pairs = self.board.get_valid_start_point_and_end_point_pairs_standard_move(self.player_colour, self.dice.get_valid_dice())
        
        print(f"Agent's choices are: {valid_start_and_end_point_pairs}")

        point_pairs_shortlist = []
        for point_pairs in valid_start_and_end_point_pairs:
            (start_point, end_point) = point_pairs
            print(f"End point is {end_point}")
            if self.board.is_players_blot(self.player_colour, start_point) and self.board.is_players(end_point, self.player_colour):
                point_pairs_shortlist.append((start_point, end_point))
            elif self.board.is_blot(self.player_colour, end_point):
                point_pairs_shortlist.append((start_point, end_point))
            elif self.board.is_players(end_point, self.player_colour):
                point_pairs_shortlist.append((start_point, end_point))

        if len(point_pairs_shortlist) == 0:
            print("If len is being run")
            point_pairs_shortlist = valid_start_and_end_point_pairs
            
        point_pairs_shortlist_as_choices = [i for i in range(len(point_pairs_shortlist))]
        choice = random.choice(point_pairs_shortlist_as_choices)
        print(f"Agent's chose index: {choice}")
        start_and_end_point = point_pairs_shortlist[choice]
        print(f"Start point and end point {start_and_end_point}")
        start_point = start_and_end_point[0]
        end_point = start_and_end_point[1]
        self.board.move(self.player_colour, start_point, end_point)
        chosen_die = abs(start_point - end_point)
        self.dice.mark_die_as_used(chosen_die)
        print(f"Agent moved from {start_point} to {end_point}")
        print("Move Valid")
        #time.sleep(1)
        return True
    
    def move_bar(self):
        if self.player_colour == "Yellow": 
            start_point = 25
        else:
            start_point = 0
        
        valid_end_points = self.board.get_valid_moves_from_bar(self.player_colour, self.dice.get_valid_dice())
        print(f"Agent's choices are: {valid_end_points}")
        valid_end_points_as_choices = [i for i in range(len(valid_end_points))]
        choice = random.choice(valid_end_points_as_choices)
        print(f"Agent's chose index: {choice}")
        end_point = valid_end_points[choice]
        print(f"Agent moved from the bar to {end_point}")

        chosen_die = abs(start_point - end_point)
        self.board.enter(self.player_colour, end_point)
        self.dice.mark_die_as_used(chosen_die)
        print("Move Valid")
        #time.sleep(1)
        return True
    
    def move_home(self):
        valid_start_and_end_point_pairs = self.board.get_valid_start_point_and_end_point_pair_home_move(self.player_colour, self.dice.get_valid_dice())
        start_and_end_points_as_choices = [i for i in range(len(valid_start_and_end_point_pairs))]

        print(f"Agent's choices are: {valid_start_and_end_point_pairs}")
        choice = random.choice(start_and_end_points_as_choices)
        print(f"Agent's chose index: {choice}")
        start_and_end_point = valid_start_and_end_point_pairs[choice]
        print(f"Start point and end point {start_and_end_point}")
        start_point = start_and_end_point[0]
        end_point = start_and_end_point[1]
        self.board.move(self.player_colour, start_point, end_point)
        chosen_die = abs(start_point - end_point)
        while_loop_counter = chosen_die
        while chosen_die not in self.dice.get_valid_dice():
            chosen_die += 1
            while_loop_counter += 1
            if while_loop_counter > 7: break
        self.dice.mark_die_as_used(chosen_die)
        print(f"Agent moved from {start_point} to {end_point}")
        print("Move Valid")
        #time.sleep(1)
        return True