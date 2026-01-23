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
    current_game = None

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
                state = menu.win_menu(SCREEN, events, last_errors)
            case "loose":
                state = menu.loose_menu(SCREEN, events, last_target_word)

            # GAME DIFFICULTY PLAYED ON 
            case "easy_hangman" | "medium_hangman" | "hard_hangman":
                # 1. Si aucun jeu n'est en cours, on en crée un
                if current_game is None:
                    diff = state.split("_")[0] # Récupère "easy", "medium" ou "hard"
                    current_game = hanged_man.HangmanGame(diff, all_words)

                # 2. On met à jour la logique
                new_state, data = current_game.update(events)
                
                # 3. On dessine
                current_game.draw(SCREEN)

                # 4. Si le jeu renvoie un résultat, on change d'état et on détruit l'objet
                if new_state:
                    state = new_state
                    if new_state == "win": last_errors = data
                    else: last_target_word = data
                    current_game = None # On "nettoie" la partie pour la suivante
            # QUIT
            case "quit":
                run = False
            case _:
                pass #error


        pygame.display.flip()

    pygame.quit()
    sys.exit()