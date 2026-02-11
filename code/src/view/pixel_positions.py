class Pixel_Positions:

    def __init__(self):
        self.x_pixel_coords = [66, 134, 202, 268, 338, 408, 531, 599, 667, 735, 803, 871]
        self.x_pixel_coords.reverse()
        self.bench = 24
        self.far_bench = 456

    def get_pixel_coords(self, position):
        index, height = position[0] - 1, position[1]
        if height > 5:
            height = 5
        if index >= 12:
            x_pos = self.x_pixel_coords[23-index]
            y_pos = self.far_bench - (42 * height)
        else:
            x_pos = self.x_pixel_coords[index]
            y_pos = self.bench + (42 * (height - 1))

        return x_pos, y_pos

    def get_bar_coords(self, player_colour):
        x_pos = 470
        if player_colour == "Yellow":
            y_pos = 180
        elif player_colour == "Purple":
            y_pos = 250
        return x_pos, y_pos
