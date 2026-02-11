import gui
import pygame
import time

pygame.init()
ui = gui.Gui()
player_1 = "yellow"
player_2 = "purple"

# test place function

# test 1 - place three counters on point 1


def test_1():
    print("Start test_1: place three counters on point 1")
    time.sleep(3)
    for x in range(1, 4):
        ui.place(player_1, (1, x))
    time.sleep(3)
    print("End test_1")
    ui.clear_board()

# test 2 - place six counters on point 1


def test_2():
    print("Start test_2: place six counters on point 1")
    time.sleep(3)
    for x in range(1, 7):
        ui.place(player_1, (1, x))
    print("End test_2")
    time.sleep(3)
    ui.clear_board()

# test 3 - place thirteen counters on point 1


def test_3():
    print("Start test_3: place thirteen counters on point 1")
    time.sleep(3)
    for x in range(1, 14):
        ui.place(player_1, (1, x))
    time.sleep(3)
    print("End test_3")
    ui.clear_board()


test_1()
test_2()
test_3()
