import gui
import pygame
import time

pygame.init()
ui = gui.Gui()
player_1 = "yellow"
player_2 = "purple"

# test place_on_bar function

# test 1 - place one counter on the bar and then remove it


def test_1():
    print("Start test_1: place one counter on the bar")
    ui.place_on_bar(player_1, 1)
    ui.place_on_bar(player_2, 1)
    time.sleep(3)
    ui.remove_from_bar(player_1, 1)
    ui.remove_from_bar(player_2, 1)
    time.sleep(3)
    print("End test_1")
    ui.clear_board()


# test 2 - place two counters on bar and then remove one
def test_2():
    print("Start test_2: place two counters on bar and then remove one")
    for x in range(1, 3):
        ui.place_on_bar(player_1, x)
    time.sleep(3)
    ui.remove_from_bar(player_1, 2)
    print("End test_1")
    time.sleep(3)
    ui.clear_board()


test_1()
test_2()
