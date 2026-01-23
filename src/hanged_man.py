import pygame
import random

class HangmanGame:
    def __init__(self, difficulty, all_words):
        # On initialise les données PROPRES à cette instance
        self.target_word = random.choice(all_words[difficulty]).upper()
        print(f"DEBUG: Mot choisi -> {self.target_word}")
        self.guessed_letters = []
        self.errors = 0
        self.font = pygame.font.SysFont("Arial", 50)

    def update(self, events):
        # Logique de gestion des touches
        for event in events:
            if event.type == pygame.KEYDOWN:
                letter = pygame.key.name(event.key).upper()
                if len(letter) == 1 and letter.isalpha():
                    if letter not in self.guessed_letters:
                        self.guessed_letters.append(letter)
                        if letter not in self.target_word:
                            self.errors += 1

        # Vérification victoire/défaite
        if all(char in self.guessed_letters for char in self.target_word):
            return "win", self.errors
        if self.errors >= 7:
            return "loose", self.target_word
            
        return None, None # La partie continue

    def draw(self, screen):
        # Affichage
        display_word = ""
        for char in self.target_word:
            display_word += (char if char in self.guessed_letters else "_") + " "
            
        text_surf = self.font.render(display_word, True, (0, 0, 0))
        screen.blit(text_surf, (300, 400))
        # Ici tu pourras ajouter self.draw_hangman(screen)