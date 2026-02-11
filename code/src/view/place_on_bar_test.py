import gui
import pygame
import time

pygame.init()
ui = gui.Gui()
player_1 = "yellow"
player_2 = "purple"

# test place_on_bar function

# test 1 - place one counter on the bar


def test_1():
    print("Start test_1: place one counter on the bar")
    time.sleep(3)
    ui.place_on_bar(player_1, 1)
    ui.place_on_bar(player_2, 1)
    time.sleep(3)
    print("End test_1")
    ui.clear_board()

# test 2 - place two counters on the bar


def test_2():
    print("Start test_2: place two counters on the bar")
    time.sleep(3)
    ui.place_on_bar(player_1, 2)
    ui.place_on_bar(player_2, 2)
    time.sleep(3)
    print("End test_2")
    ui.clear_board()

# test 3 - place fifteen counters on the bar


def test_3():
    print("Start test_3: place fifteen counters on the bar")
    time.sleep(3)
    ui.place_on_bar(player_1, 15)
    ui.place_on_bar(player_2, 15)
    time.sleep(3)
    print("End test_3")
    ui.clear_board()


test_1()
test_2()
test_3()
