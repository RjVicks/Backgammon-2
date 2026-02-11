import random
import time
import dice

class Player:

    def __init__(self, player_colour, board):
        self.player_colour = player_colour
        self.board = board
        self.dice = dice.Dice()

    def take_turn(self):
        print("{}'s Turn".format(self.player_colour))
        self.board.print()
        print("")
        if self.board.has_won(self.player_colour):
                return True
        move_count = 0
        self.dice.roll_dice()
        print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\nNew Turn " + "-" * 190)
        
        while not move_count == self.dice.get_number_of_dice():
            
            print("{}'s Turn".format(self.player_colour))
            print("Move number: {}".format(move_count))
            self.board.print()
            print("")
            self.dice.print_dice()
            if self.board.is_on_bar(self.player_colour):
                if not self.board.is_valid_moves_from_bar(self.player_colour, self.dice.get_valid_dice()):
                    print("No Valid Moves")
                    #time.sleep(1)
                    return False
                elif self.move_bar():
                    move_count += 1
            elif self.board.is_home(self.player_colour):
                if not self.board.is_valid_moves_home(self.player_colour, self.dice.get_valid_dice()):
                    print("No Valid Moves")
                    #time.sleep(1)
                    return False
                if self.move_home():
                    move_count += 1
            else:
                if not self.board.is_valid_moves_standard(self.player_colour, self.dice.get_valid_dice()):
                    print("No Valid Moves")
                    #time.sleep(1)
                    return False
                if self.move_standard():
                    move_count += 1

            if self.board.has_won(self.player_colour):
                return True
            print("\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n")
            print("-" * 199)     


        return False      

    def move_standard(self):
        start_point, end_point = self.get_start_point_and_end_point()
        chosen_die = abs(start_point - end_point)
            
        if self.dice.is_valid_dice_roll_standard(chosen_die, start_point, end_point, self.player_colour, self.board):
            self.board.move(self.player_colour, start_point, end_point)
            self.dice.mark_die_as_used(chosen_die)
            print("Move Valid")
            #time.sleep(1)
            return True
        else:
            print("Move Not Valid")
            #time.sleep(1)
            return False

    def move_bar(self):
        print("You're on the bar!")
        end_point = int(input("Please enter a ending position: "))
        if self.player_colour == "Yellow": 
            start_point = 25
        else:
            start_point = 0
        chosen_die = abs(start_point - end_point)


        if self.dice.is_valid_dice_roll_from_bar(chosen_die, start_point, end_point, self.player_colour, self.board):
            self.board.enter(self.player_colour, end_point)
            self.dice.mark_die_as_used(chosen_die)
            print("Move Valid")
            time.sleep(1)
            return True
        else:
            print("Move Not Valid")
            time.sleep(1)
            return False

    def move_home(self):
        print("You're home!")
        start_point, end_point = self.get_start_point_and_end_point()
        chosen_die = abs(start_point - end_point)
        min_empty_point = self.board.get_min_empty_point(self.player_colour)
        
        if self.player_colour == "Yellow" and end_point == 0 and (chosen_die in self.dice.get_valid_dice() or chosen_die == min_empty_point - 1):
            valid_moves = self.board.get_valid_start_points_for_bear_off(self.player_colour, min_empty_point)
            """if chosen_die == min_empty_point - 1:
                print(f"if is being run {chosen_die}")
                chosen_die = min_empty_point + 1
                print(f"this is the Chosen die0: {chosen_die}")"""
            if start_point in valid_moves:
                self.move(start_point, end_point)
                while_loop_counter = chosen_die
                while chosen_die not in self.dice.get_valid_dice():
                    chosen_die += 1
                    while_loop_counter += 1
                    if while_loop_counter > 7: break
                self.dice.mark_die_as_used(chosen_die)
                print("Move Valid")
                time.sleep(1)
                return True
            else:
                print("Move Not Valid")
                time.sleep(1)
                return False
                

        elif self.player_colour == "Purple" and end_point == 25 and (chosen_die in self.dice.get_valid_dice() or chosen_die == (25 - min_empty_point - 1)):
            valid_moves = self.board.get_valid_start_points_for_bear_off(self.player_colour, min_empty_point)
            """if chosen_die == (25 - min_empty_point - 1):
                chosen_die = 25 - min_empty_point"""
            if start_point in valid_moves:
                self.move(start_point, end_point)
                while_loop_counter = chosen_die
                while chosen_die not in self.dice.get_valid_dice():
                    chosen_die += 1
                    while_loop_counter += 1
                    if while_loop_counter > 7: break
                self.dice.mark_die_as_used(chosen_die)
            else:
                print("Move Not Valid")
                time.sleep(1)
                return False


        else: #move within the base but not bear off

            if self.dice.is_valid_dice_roll_standard(chosen_die, start_point, end_point, self.player_colour, self.board):
                
                self.move(start_point, end_point)
                self.dice.mark_die_as_used(chosen_die)
            else:
                print("Move Not Valid")
                time.sleep(1)
                return False
        return True
 
    def move(self, start_point, end_point):
        self.board.move(self.player_colour, start_point, end_point)
        return True

    def enter(self, start_point, end_point):
        self.board.enter(self.player_colour, start_point, end_point)
        return True
        
    def get_start_point_and_end_point(self):
        start_point = self.get_and_check_start_point()
        end_point = self.get_and_check_end_point()
        return start_point, end_point
    
    def get_and_check_start_point(self):
        while True:
            user_input1 = input("Please enter a starting position: ")
            
            try:
                start_point = int(user_input1)

                if start_point in self.board.get_valid_start_points(self.player_colour):
                    return start_point
                else:
                    print('Please enter a valid starting position')
            except ValueError:
                print('Please enter a valid starting position')
            
    def get_and_check_end_point(self):
        while True:
            user_input1 = input("Please enter an ending position: ")
            try:
                end_point = int(user_input1)

                if end_point in self.board.get_valid_end_points(self.player_colour, self.dice.get_valid_dice()):
                    return end_point
                else:
                    print('Please enter a valid ending position')
            except ValueError:
                print('Please enter a valid ending position')

    def has_won(self):
        return self.board.has_won(self.player_colour)
    
    def bear_off(self, start_point):
        self.board.bear_off(start_point)
    

