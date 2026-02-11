import gui
import pygame
import time

pygame.init()
ui = gui.Gui()
player_1 = "Yellow"
player_2 = "Purple"

# test enter function

# test 1 - place one counter on the bar and then enter to point 1


def test_1():
    print("Start test_1: place one counter on the bar and then enter to point 1")
    ui.place_on_bar(player_1, 1)
    time.sleep(3)
    ui.enter(player_1, player_2, (1, 1), 1)
    print("End test_1")
    time.sleep(3)
    ui.clear_board()


# test 2 - place one counter on bar, and one counter on point 1 and then enter to point 1
def test_2():
    print("Start test_2: place one counter on the bar, and one counter on point 1 and then enter to point 1")
    ui.place_on_bar(player_1, 1)
    ui.place(player_1, (1, 1))
    time.sleep(3)
    ui.enter(player_1, player_2, (1, 2), 1)
    print("End test_2")
    time.sleep(3)
    ui.clear_board()


# test 3 - place one counter on bar, and three counter on point 1 and then enter to point 1
def test_3():
    print("Start test_3: place one counter on the bar, and one counter on point 1 and then enter to point 1")
    ui.place_on_bar(player_1, 1)
    for x in range(1, 4):
        ui.place(player_1, (1, x))
    time.sleep(3)
    ui.enter(player_1, player_2, (1, 4), 1)
    print("End test_3")
    time.sleep(3)
    ui.clear_board()

# test 4 - place one counter on bar, and one oppposition counter on point 1 and then hit on point 1


def test_4():
    print("Start test_4: place one counter on the bar, and one counter on point 1 and then enter to point 1")
    ui.place_on_bar(player_1, 1)
    ui.place(player_2, (1, 1))
    time.sleep(3)
    ui.enter(player_1, player_2, (1, 1), 0, True)
    print("End test_4")
    time.sleep(3)
    ui.clear_board()


test_1()
test_2()
test_3()
test_4()
