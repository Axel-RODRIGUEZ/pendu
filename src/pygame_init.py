import pygame
import sys
from src import menu, hanged_man
def init():
    pygame.init()

    SCREEN = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Jeu du Pendu")
    play_button = pygame.Rect(300, 250, 200, 50)

    state = "menu"

    run = True
    while run:
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                run = False

        SCREEN.fill((255, 255, 255))

        if state == "menu":
            state = menu.display_menu(SCREEN, events)
        elif state == "diff_sub_menu":
            state = menu.display_sub_menu(SCREEN, events)
        elif state == "game":
            state = hanged_man.update(SCREEN, events)
        elif state == "quit":
            run = False


        pygame.display.flip()

    pygame.quit()
    sys.exit()