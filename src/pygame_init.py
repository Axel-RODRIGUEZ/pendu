import pygame
import sys
from src import menu, hanged_man, json
def init():

    pygame.init()

    SCREEN = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Jeu du Pendu")
    all_words = json.load_json()


    state = "menu"
    last_target_word = ""
    last_errors = 0

    run = True
    while run:
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                run = False

        SCREEN.fill((255, 255, 255))

        match state:
            #MENU AND SUB MENUS
            case "menu":
                state = menu.display_menu(SCREEN, events)
            case "difficulty_menu":
                state = menu.display_sub_menu(SCREEN, events)
            case "word_list_menu":
                state = menu.word_list_sub_menu(SCREEN, events)
            case "score_menu":
                state = menu.score_sub_menu(SCREEN, events)
            case "win":
                state = hanged_man.win_menu(SCREEN, events, last_errors)
            case "loose":
                state = hanged_man.loose_menu(SCREEN, events, last_target_word)

            # GAME DIFFICULTY PLAYED ON 
            case "easy_hangman":
                result = hanged_man.Easy_Gamemode.easy_gamemode(SCREEN, events, all_words)
                state = result[0]
                if state == "win":
                    last_errors = result[1]
                elif state == "loose":
                    last_target_word = result[1]
                    
            case "medium_hangman":
                state = hanged_man.medium_gamemode(SCREEN, events)
            case "hard_hang":
                state = hanged_man.hard_gamemode(SCREEN, events)

            # QUIT
            case "quit":
                run = False
            case _:
                pass #error


        pygame.display.flip()

    pygame.quit()
    sys.exit()