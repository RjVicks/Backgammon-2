import sys
sys.path.append("C:/Users/rober/Desktop/Ultra-Filesystem/Academic/Computer Science/Programming Languages/Python/Backgammon#2/code")

import gui
import pygame
import time




pygame.init()
ui = gui.Gui()
player_1 = "Yellow"
player_2 = "Purple"

# test remove function

# test 1 - place one counter on point 1 and an opponent's on point 2 and then hit from point 2 to point 1


def test_1():
    print("Start test_1: place one counter on point 1 and an opponent's on point 2 and then hit from point 2 to point 1")
    ui.place(player_1, (1, 1))
    ui.place(player_2, (2, 1))
    time.sleep(2)
    ui.hit(player_1, player_2, (1, 1), (2, 1), 1)

    print("End test_1")
    time.sleep(2)
    ui.clear_board()

# test 2 - place two counters on point 1 and an opponent's on point 2


def test_2():
    print("Start test_2: place one counter on point 1 and an opponent's on point 2 and then hit from point 2 to point 1")
    for x in range(1, 3):
        ui.place(player_1, (1, x))
    ui.place(player_2, (2, 1))
    time.sleep(2)
    ui.hit(player_1, player_2, (1, 2), (2, 1), 1)

    print("End test_2")
    time.sleep(2)
    ui.clear_board()


test_1()
test_2()
