import gui
import pygame
import time

pygame.init()
ui = gui.Gui()
player_1 = "yellow"
player_2 = "purple"

# test move_to_bar function
# test 1 - place one counter on point 1 and move to the bar


def test_1():
    print("Start test_1: place one counter on point 1 and move to the bar")
    ui.place(player_1, (1, 1))
    time.sleep(2)
    ui.move_to_bar(player_1, (1, 1), 1)
    print("End test_1")
    time.sleep(2)
    ui.clear_board()

# test 2 - place two counters on point 1 and move both of them to the bar


def test_2():
    print("Start test_2: place two counters on point 1 and move both of them to the bar")
    for x in range(1, 3):
        ui.place(player_1, (1, x))
    time.sleep(2)
    ui.move_to_bar(player_1, (1, 2), 1)
    ui.move_to_bar(player_1, (1, 1), 2)
    print("End test_2")
    time.sleep(2)
    ui.clear_board()

# test 3 - place four counters on point 1 and move them all to the bar


def test_3():
    print("Start test_3: place four counters on point 1 and move them all to the bar")
    for x in range(1, 5):
        ui.place(player_1, (1, x))
    time.sleep(2)
    ui.move_to_bar(player_1, (1, 4), 1)
    ui.move_to_bar(player_1, (1, 3), 2)
    ui.move_to_bar(player_1, (1, 2), 3)
    ui.move_to_bar(player_1, (1, 1), 4)
    print("End test_2")
    time.sleep(2)
    ui.clear_board()


test_1()
test_2()
test_3()
