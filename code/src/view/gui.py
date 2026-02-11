import pygame
import src.view.pixel_positions as pixel_positions


class Gui:

    def __init__(self, setup=False):
        self.point_coords = pixel_positions.Pixel_Positions()
        self.imgs, self.number_imgs = self.get_imgs()

        pygame.display.set_caption("Backgammon")
        screen_width, screen_height = 980, 480
        self.screen = pygame.display.set_mode((screen_width, screen_height))
        self.screen.blit(self.imgs['Board'], (0, 0))
        pygame.display.flip()
        if setup:
            self.set_up_board()

    def get_imgs(self):
        directory_root_path = "C:/Users/rober/Desktop/Ultra-Filesystem/Academic/Computer Science/Programming Languages/Python/Backgammon#2/code/src/view/imgs/png"
        board_img_path = directory_root_path + "/board.png"
        yellow_counter_img_path = directory_root_path +"/yellow_counter.png"
        purple_counter_img_path = directory_root_path +"/purple_counter.png"
        board_img = pygame.image.load(board_img_path)
        yellow_counter = pygame.image.load(yellow_counter_img_path)
        purple_counter = pygame.image.load(purple_counter_img_path)

        imgs = {'Board': board_img, 'Yellow': yellow_counter, 'Purple': purple_counter}

        one_img_path = directory_root_path + "/one.png"
        two_img_path = directory_root_path + "/two.png"
        three_img_path = directory_root_path + "/three.png"
        four_img_path = directory_root_path + "/four.png"
        five_img_path = directory_root_path + "/five.png"
        six_img_path = directory_root_path + "/six.png"
        seven_img_path = directory_root_path + "/seven.png"
        eight_img_path = directory_root_path + "/eight.png"
        nine_img_path = directory_root_path + "/nine.png"
        ten_img_path = directory_root_path + "/ten.png"
        eleven_img_path = directory_root_path + "/eleven.png"
        twelve_img_path = directory_root_path + "/twelve.png"
        thirteen_img_path = directory_root_path + "/thirteen.png"
        fourteen_img_path = directory_root_path + "/fourteen.png"
        fifteen_img_path = directory_root_path + "/fifteen.png"
        one_img = pygame.image.load(one_img_path)
        two_img = pygame.image.load(two_img_path)
        three_img = pygame.image.load(three_img_path)
        four_img = pygame.image.load(four_img_path)
        five_img = pygame.image.load(five_img_path)
        six_img = pygame.image.load(six_img_path)
        seven_img = pygame.image.load(seven_img_path)
        eight_img = pygame.image.load(eight_img_path)
        nine_img = pygame.image.load(nine_img_path)
        ten_img = pygame.image.load(ten_img_path)
        eleven_img = pygame.image.load(eleven_img_path)
        twelve_img = pygame.image.load(twelve_img_path)
        thirteen_img = pygame.image.load(thirteen_img_path)
        fourteen_img = pygame.image.load(fourteen_img_path)
        fifteen_img = pygame.image.load(fifteen_img_path)
        number_imgs = [one_img, two_img, three_img, four_img, five_img, six_img, seven_img, eight_img, nine_img, ten_img,
                       eleven_img, twelve_img, thirteen_img, fourteen_img, fifteen_img]

        return imgs, number_imgs

    def clear_board(self):
        self.screen.blit(self.imgs['Board'], (0, 0))
        pygame.display.flip()

    def set_up_board(self):
        for x in range(1, 6):
            self.place("Yellow", (6, x))
            self.place("Yellow", (13, x))
            self.place("Purple", (12, x))
            self.place("Purple", (19, x))
        for x in range(1, 4):
            self.place("Yellow", (8, x))
            self.place("Purple", (17, x))
        for x in range(1, 3):
            self.place("Yellow", (24, x))
            self.place("Purple", (1, x))

    def place(self, player_colour, position):
        height = position[1]
        if height > 5:
            counter_coordinates = self.point_coords.get_pixel_coords(position)
            if height > 6:
                counter_rect = self.screen.blit(self.imgs[player_colour], counter_coordinates)
                pygame.display.update(counter_rect)

            number_graphic_coordinates = counter_coordinates[0] + 12, counter_coordinates[1] + 7
            number_rect = self.screen.blit(self.number_imgs[height - 1], number_graphic_coordinates)
            pygame.display.update(number_rect)

        else:
            counter_coordinates = self.point_coords.get_pixel_coords(position)
            counter_rect = self.screen.blit(self.imgs[player_colour], counter_coordinates)
            pygame.display.update(counter_rect)

    def place_on_bar(self, player_colour, num_on_bar):
        counter_coordinates = self.point_coords.get_bar_coords(player_colour)
        counter_rect = self.screen.blit(self.imgs[player_colour], counter_coordinates)
        pygame.display.update(counter_rect)
        number_graphic_coordinates = counter_coordinates[0] + 12, counter_coordinates[1] + 7
        number_rect = self.screen.blit(self.number_imgs[num_on_bar - 1], number_graphic_coordinates)
        pygame.display.update(number_rect)

    def remove(self, player_colour, position):
        height = position[1]
        if height > 6:
            counter_coordinates = self.point_coords.get_pixel_coords(position)
            counter_rect = self.screen.blit(self.imgs[player_colour], counter_coordinates)
            pygame.display.update(counter_rect)

            number_graphic_coordinates = counter_coordinates[0] + 12, counter_coordinates[1] + 7
            number_rect = self.screen.blit(self.number_imgs[height - 2], number_graphic_coordinates)
            pygame.display.update(number_rect)
        elif height > 5:
            counter_coordinates = self.point_coords.get_pixel_coords(position)
            counter_rect = self.screen.blit(self.imgs[player_colour], counter_coordinates)
            pygame.display.update(counter_rect)
        else:
            counter_coordinates = self.point_coords.get_pixel_coords(position)
            counter_rect = pygame.Rect(counter_coordinates, (42, 42))
            self.screen.blit(self.imgs['Board'], counter_rect, counter_rect)
            pygame.display.update(counter_rect)

    def remove_from_bar(self, player_colour, num_on_bar):
        counter_coordinates = self.point_coords.get_bar_coords(player_colour)
        counter_rect = pygame.Rect(counter_coordinates, (42, 42))
        self.screen.blit(self.imgs['Board'], counter_rect, counter_rect)
        pygame.display.update(counter_rect)
        if num_on_bar > 1:
            self.place_on_bar(player_colour, num_on_bar-1)

    def move(self, player_colour, opponent_colour, start_position, end_position, num_on_bar, hit=False):
        self.remove(player_colour, start_position)
        if hit:
            self.move_to_bar(opponent_colour, end_position, num_on_bar+1)
        self.place(player_colour, end_position)

    def move_to_bar(self, player_colour, start_position, num_on_bar):
        self.remove(player_colour, start_position)
        self.place_on_bar(player_colour, num_on_bar)

    def enter(self, player_colour, opponent_colour, end_position, num_on_bar, hit=False):
        self.remove_from_bar(player_colour, num_on_bar)
        if hit:
            self.move_to_bar(opponent_colour, end_position, num_on_bar+1)
        self.place(player_colour, end_position)