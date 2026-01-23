import pygame
import random

class HangmanGame:
    def __init__(self, difficulty, all_words):

        self.target_word = random.choice(all_words[difficulty]).upper()
        self.guessed_letters = []
        self.errors = 0
        self.font = pygame.font.SysFont("Arial", 50)
        print(f"Partie lancée ! Mot à deviner : {self.target_word}") 

    def update(self, events):
  
        for event in events:
            if event.type == pygame.KEYDOWN:
                letter = pygame.key.name(event.key).upper()
                if len(letter) == 1 and letter.isalpha():
                    if letter not in self.guessed_letters:
                        self.guessed_letters.append(letter)
                        if letter not in self.target_word:
                            self.errors += 1


        if all(char in self.guessed_letters for char in self.target_word):
            return "win", self.errors
        if self.errors >= 7:
            return "loose", self.target_word
            
        return None, None

    def draw(self, screen):
 
        
   
        display_word = ""
        for char in self.target_word:
            display_word += (char if char in self.guessed_letters else "_") + " "
            
        text_surf = self.font.render(display_word, True, (0, 0, 0))
        screen.blit(text_surf, (350, 400))
        
        self.draw_hangman(screen)

    def draw_hangman(self, screen):

        color = (0, 0, 0)
        pygame.draw.line(screen, color, (100, 500), (300, 500), 5) 
        pygame.draw.line(screen, color, (200, 500), (200, 150), 5) 
        pygame.draw.line(screen, color, (200, 150), (350, 150), 5) 
        pygame.draw.line(screen, color, (350, 150), (350, 200), 5) 

        if self.errors >= 1: pygame.draw.circle(screen, color, (350, 230), 30, 3) 
        if self.errors >= 2: pygame.draw.line(screen, color, (350, 260), (350, 380), 3) 
        if self.errors >= 3: pygame.draw.line(screen, color, (350, 280), (300, 330), 3) 
        if self.errors >= 4: pygame.draw.line(screen, color, (350, 280), (400, 330), 3) 
        if self.errors >= 5: pygame.draw.line(screen, color, (350, 380), (300, 450), 3) 
        if self.errors >= 6: pygame.draw.line(screen, color, (350, 380), (400, 450), 3) 
