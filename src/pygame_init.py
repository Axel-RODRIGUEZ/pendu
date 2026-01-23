import pygame
import sys
from src import menu, hanged_man, json
def init():

    pygame.init()

    SCREEN = pygame.display.set_mode((800, 600))
    pygame.display.set_caption("Jeu du Pendu")

    all_words = json.load_json()
    input_box = None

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
                state = menu.word_list_sub_menu(SCREEN, events, all_words)
        
                if state == "add_word_mode":
                    input_box = json.TextInput(300, 250, 200, 50)

            case "add_word_mode":
                new_state, new_word = menu.add_word_screen(SCREEN, events, input_box)
                state = new_state
                
                if new_word:
                    success = json.add_word(new_word, all_words)
                    if success:
                        print(f"'{new_word}' ajouté avec succès !")
                    input_box = None 

            case "delete_word_mode":
                new_state, word_to_delete = menu.delete_word_screen(SCREEN, events, all_words)
                state = new_state
                
                if word_to_delete:
                    success = json.delete_word_from_json(word_to_delete, all_words)
                    
            case "score_menu":
                state = menu.score_sub_menu(SCREEN, events)
            case "win":
                state = menu.win_menu(SCREEN, events, last_errors)
            case "loose":
                state = menu.loose_menu(SCREEN, events, last_target_word)

            # DIFFICULTY
            case "easy_hangman" | "medium_hangman" | "hard_hangman":
                if current_game is None:
                    diff = state.split("_")[0]
                    current_game = hanged_man.HangmanGame(diff, all_words)

                new_state, data = current_game.update(events)
                
                current_game.draw(SCREEN)

                if new_state:
                    state = new_state
                    if new_state == "win": last_errors = data
                    else: last_target_word = data
                    current_game = None 

            # QUIT
            case "quit":
                run = False
            case _:
                pass #error


        pygame.display.flip()

    pygame.quit()
    sys.exit()