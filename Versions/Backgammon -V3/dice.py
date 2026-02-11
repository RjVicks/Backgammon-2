import random

class Dice():

    def __init__(self) -> None:
        self.dice = []

    def roll_dice(self):
        roll_0 = random.randint(1, 6)
        roll_1 = random.randint(1, 6)
        if roll_0 == roll_1:
            self.dice = [[roll_0, True], [roll_0, True], [roll_1, True], [roll_1, True]]
        else:
            self.dice = [[roll_0, True],[roll_1, True]]

    def choose_dice(self):
        while True:
            user_input1, user_input2 = self.get_dice_rolls_from_user_input()
            
            try:
                roll_0 = int(user_input1)
                roll_1 = int(user_input2)
                if (roll_0 >= 1 and roll_0 <= 6) and (roll_1 >= 0 and roll_1 <=6):
                    if roll_0 == roll_1:
                        self.dice = [[roll_0, True], [roll_0, True], [roll_1, True], [roll_1, True]]
                    else:
                        self.dice = [[roll_0, True], [roll_1, True]]
                    return True
                else:
                    print('Please enter a number between 1 and 6')
            except ValueError:
                print('Please enter a number between 1 and 6')

    def get_dice_rolls_from_user_input(self):
        user_input1 = input("Choose die 1: ")
        user_input2 = input("Choose die 2: ")

        return user_input1, user_input2
            
    def set_dice(self, roll_0, roll_1):
        if roll_0 == roll_1:
            self.dice = [[roll_0, True], [roll_0, True], [roll_1, True], [roll_1, True]]
        else:
            self.dice = [[roll_0, True],[roll_1, True]]
    
    def get_number_of_dice(self):
        return len(self.dice)
    
    def mark_die_as_used(self, die_value):
        found = False
        for i,x in enumerate(self.dice):
            """print("i", i)
            print(x[0])
            print(type(x[0]))
            print(x[0]== die_value)
            print(x[1])
            print(not found)"""
            if x[0] == die_value and x[1] and not found:
                """print("If")"""
                self.dice[i][1] = False
                found = True
            else:
                """print("Else")"""
    
    def print_dice(self):
        unused_die = [x[0] for x in self.dice if x[1]]
        while len(unused_die) != 4:
            unused_die.append("-")
        print("Dice: {} {} {} {}".format(unused_die[0], unused_die[1], unused_die[2], unused_die[3]))

    def get_valid_dice(self) -> list:
        return [x[0] for x in self.dice if x[1]]

    def is_valid_dice_roll_standard(self, chosen_die, start_point, end_point, player_colour, board) -> list:
        valid_rolls = self.get_valid_dice()
        if board.is_empty(start_point) or not board.is_players(start_point, player_colour):
            return False
        if player_colour == "Yellow": 
            if (board.is_empty(end_point) or board.is_blot("Purple", end_point) or (not board.is_blocked("Yellow", end_point))) and (chosen_die in valid_rolls):
                return True
            else: 
                return False
        else:
            if (board.is_empty(end_point) or board.is_blot("Yellow", end_point) or (not board.is_blocked("Purple", end_point)))and (chosen_die in valid_rolls):
                return True
            else: 
                return False
            
    def is_valid_dice_roll_from_bar(self, chosen_die, start_point, end_point, player_colour, board):
        valid_rolls = self.get_valid_dice()
        if player_colour == "Yellow":
            if (board.is_empty(end_point) or board.is_blot("Purple", end_point) or (not board.is_blocked("Yellow", end_point))) and (chosen_die in valid_rolls):
                    return True
            else:
                return False
        else:
            if (board.is_empty(end_point) or board.is_blot("Yellow", end_point) or (not board.is_blocked("Purple", end_point)))and (chosen_die in valid_rolls):
                    return True
            else:
                return False

    def is_valid_dice_roll_bear_off(self, player_colour, min_empty_point, board) -> list:
        valid_rolls = []
        if player_colour == "Yellow":
            for x in range(min_empty_point, 7):
                valid_rolls.append(x)
            for x in range(1, min_empty_point):
                if board.points[x][0] == "Empty" or board.is_blot("Purple", board.points[x][0]):
                    valid_rolls.append(x)
        else:
            for x in range(19, min_empty_point + 1):
                valid_rolls.append(x)
            for x in range(min_empty_point+1, 25):
                if board.points[x][0] == "Empty" or board.is_blot("Purple", board.points[x][0]):
                    valid_rolls.append(x)


"""die = Dice()
die.roll_dice()
die.print_dice()
print(die.get_number_of_dice())
x = int(input("Please use a die: "))
die.mark_die_as_used(x)
print(die.dice)
die.print_dice()"""