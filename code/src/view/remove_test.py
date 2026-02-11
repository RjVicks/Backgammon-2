import gui
import pygame
import time

pygame.init()
ui = gui.Gui()
player_1 = "yellow"
player_2 = "purple"

# test remove function

# test 1 - place one counter on point 1 and then remove it


def test_1():
    print("Start test_1: place one counters on point 1 and then remove it")
    for x in range(1, 2):
        ui.place(player_1, (1, x))
    time.sleep(2)
    ui.remove(player_1, (1, 1))

    print("End test_1")
    time.sleep(2)
    ui.clear_board()

# test 2 - place six counters on point 1 and then remove one counter


def test_2():
    print("Start test_2: place six counters on point 1 and then remove one")
    for x in range(1, 7):
        ui.place(player_1, (1, x))
    time.sleep(2)
    ui.remove(player_1, (1, 6))

    print("End test_2")
    time.sleep(2)
    ui.clear_board()


# test 3 - place thirteen counters on point 1 and then remove one counter


def test_3():
    print("Start test_3: place thirteen counters on point 1 and then remove one counter from point one")
    for x in range(1, 14):
        ui.place(player_1, (1, x))
    time.sleep(2)
    ui.remove(player_1, (1, 13))
    time.sleep(2)
    print("End test_3")


test_1()
test_2()
test_3()
