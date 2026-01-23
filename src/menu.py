import pygame
import sys

def display_sub_menu(screen, events):
    pass #todo

def display_menu(screen, events):
    font = pygame.font.SysFont("Arial", 30)
    buttons = [
    {"label": "Play", "rect": pygame.Rect(300, 200, 200, 50), "action": "diff_sub_menu"},
    {"label": "Score", "rect": pygame.Rect(300, 300, 200, 50), "action": "score"},
    {"label": "Quit", "rect": pygame.Rect(300, 400, 200, 50), "action": "quit"}
]
    for button in buttons:
        pygame.draw.rect(screen, (100, 100, 100), button["rect"])
        # (Ici tu ajouterais aussi le code pour afficher le texte du "label")

    # Vérifier les clics
    mouse_pos = pygame.mouse.get_pos()
    for button in buttons:
        # Couleur du bouton (Changement si survolé)
        color = (200, 0, 0) if button["rect"].collidepoint(mouse_pos) else (100, 100, 100)
        pygame.draw.rect(screen, color, button["rect"])

        # --- GESTION DU TEXTE ---
        # Render : transforme le texte en une "surface" (image)
        # Arguments : (Texte, Antialiasing, Couleur)
        text_surface = font.render(button["label"], True, (255, 255, 255))
        
        # Centrage : on récupère le rectangle du texte pour le placer au milieu du bouton
        text_rect = text_surface.get_rect(center=button["rect"].center)
        
        # Blit : on "colle" le texte sur l'écran
        screen.blit(text_surface, text_rect)

    for event in events:
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1: # Clic gauche
                for button in buttons:
                    if button["rect"].collidepoint(event.pos):
                        return button["action"] # On renvoie l'action associée
    
    return "menu"