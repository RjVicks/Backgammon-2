from src.view import gui
import pygame

pygame.init()

ui = gui.Gui()
yellow_player = "Yellow"
purple_player = "Purple"
ui.place(yellow_player, (1, 1))
pygame.time.delay(1000)
ui.move(yellow_player, purple_player, (1, 1), (3, 1), 0)
pygame.time.delay(1000)
ui.move(yellow_player, purple_player, (3, 1), (24, 3), 0)
ui.remove((24, 3))
ui.place_on_bar(yellow_player)
pygame.time.delay(1000)
ui.remove_from_bar(yellow_player)
pygame.time.delay(1000)
ui.place_on_bar(purple_player)
pygame.time.delay(1000)
ui.remove_from_bar(purple_player)

ui.place_on_bar(yellow_player)
pygame.time.delay(1000)
ui.move_from_bar(yellow_player, (1, 1))


running = True
while running:
    # event handling, gets all event from the event queue
    for event in pygame.event.get():
        # only do something if the event is of type QUIT
        if event.type == pygame.QUIT:
            # change the value to False, to exit the main loop
            running = False