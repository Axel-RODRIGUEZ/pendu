import pygame
import random
from src.menu import win_menu, loose_menu
# Variables d'état de la partie
target_word = ""
guessed_letters = []
errors = 0
game_initialized = False

class Easy_Gamemode():
    def init_easy_game(all_words):
        """Initialise une nouvelle partie"""
        global target_word, guessed_letters, errors, game_initialized
        # On pioche dans la liste "easy" de ton JSON
        target_word = random.choice(all_words["easy"]).upper()
        guessed_letters = []
        errors = 0
        game_initialized = True

    def easy_gamemode(screen, events, all_words):
        global target_word, guessed_letters, errors, game_initialized

        # 1. Si aucune partie n'est lancée, on en crée une
        if not game_initialized:
            Easy_Gamemode.init_easy_game(all_words)

        # 2. Gestion des entrées (Events)
        for event in events:
            if event.type == pygame.KEYDOWN:
                # On récupère la lettre pressée
                letter = pygame.key.name(event.key).upper()
                
                # Si c'est une lettre pas encore tentée
                if len(letter) == 1 and letter.isalpha():
                    if letter not in guessed_letters:
                        guessed_letters.append(letter)
                        # Si la lettre n'est pas dans le mot -> Erreur !
                        if letter not in target_word:
                            errors += 1

        # 3. Logique d'affichage (Dessin)
        screen.fill((255, 255, 255)) # Fond blanc
        
        # Affichage du mot caché (ex: A _ _ L E)
        display_word = ""
        for char in target_word:
            if char in guessed_letters:
                display_word += char + " "
            else:
                display_word += "_ "
                
        # Rendu du texte (utilise ta police définie au préalable)
        font = pygame.font.SysFont("Arial", 50)
        text_surface = font.render(display_word, True, (0, 0, 0))
        screen.blit(text_surface, (300, 400))

        # 4. Vérification Victoire / Défaite
        if all(char in guessed_letters for char in target_word):
            game_initialized = False
            return "win", errors
            
        if errors >= 7: # Limite de fautes
            game_initialized = False
            return "loose", target_word

        return "easy_hangman", None # On reste dans le jeu

def medium_gamemode(screen, events):
    pass

def hard_gamemode(screen, events):
    pass
