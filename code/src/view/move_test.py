import gui
import pygame
import time

pygame.init()
ui = gui.Gui()
player_1 = "Yellow"
player_2 = "Purple"

# test remove function

# test 1 - place one counter on point 1 and then move it to point 2


def test_1():
    print("Start test_1: place one counter on point 1 and then move it to point 2")
    for x in range(1, 2):
        ui.place(player_1, (1, x))
    time.sleep(2)
    ui.move(player_1, player_2, (1, 1), (2, 1), 0)

    print("End test_1")
    time.sleep(2)
    ui.clear_board()

# test 2 - place six counters on point 1, and five on point 4, then move one to point 4


def test_2():
    print("Start test_2: place six counters on point 1 and move one to point 4")
    for x in range(1, 7):
        ui.place(player_1, (1, x))
    for x in range(1, 6):
        ui.place(player_1, (4, x))
    time.sleep(2)
    ui.move(player_1, player_2, (1, 6), (4, 6), 0)

    print("End test_2")
    time.sleep(2)
    ui.clear_board()

# test 3 place ten counter on point 1 and eight on point 4, then move one to point 4


def test_3():
    print("Start test_3: place ten counter on point 1 and eight on point 4, then move one to point 4")
    for x in range(1, 11):
        ui.place(player_1, (1, x))
    for x in range(1, 9):
        ui.place(player_1, (4, x))
    time.sleep(2)
    ui.move(player_1, player_2, (1, 10), (4, 9), 0)

    print("End test_3")
    time.sleep(2)
    ui.clear_board()

# test 4 - place one counter on point one, one opponent on point two and then hit from point


def test_4():
    print("Start test_4: place one counter on point one, one opponent on point two and then hit from point")
    ui.place(player_1, (1, 1))
    ui.place(player_2, (2, 1))
    time.sleep(2)
    ui.move(player_1, player_2, (1, 1), (2, 1), 0, True)

    print("End test_4")
    time.sleep(1000)
    ui.clear_board()


# test_1()
# test_2()
# test_3()
test_4()
