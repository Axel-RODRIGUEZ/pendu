import pygame

def display_menu(screen, events):
    font = pygame.font.SysFont("Arial", 30)
    buttons = [
    {"label": "Play", "rect": pygame.Rect(300, 200, 200, 50), "action": "difficulty_menu"},
    {"label": "Word List", "rect": pygame.Rect(300, 300, 200, 50), "action": "word_list_menu"},
    {"label": "Score", "rect": pygame.Rect(300, 400, 200, 50), "action": "score_menu"},
    {"label": "Quit", "rect": pygame.Rect(300, 500, 200, 50), "action": "quit"}
]
    mouse_pos = pygame.mouse.get_pos()
    for button in buttons:
        color = (200, 0, 0) if button["rect"].collidepoint(mouse_pos) else (100, 100, 100)
        pygame.draw.rect(screen, color, button["rect"])

        text_surface = font.render(button["label"], True, (255, 255, 255))
        text_rect = text_surface.get_rect(center=button["rect"].center)
        screen.blit(text_surface, text_rect)

    for event in events:
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                for button in buttons:
                    if button["rect"].collidepoint(event.pos):
                        return button["action"]
    
    return "menu"

def display_sub_menu(screen, events):
    font = pygame.font.SysFont("Arial", 30)
    buttons = [
    {"label": "Easy", "rect": pygame.Rect(300, 200, 200, 50), "action": "easy_hangman"},
    {"label": "Medium", "rect": pygame.Rect(300, 300, 200, 50), "action": "medium_hangman"},
    {"label": "Hard", "rect": pygame.Rect(300, 400, 200, 50), "action": "hard_hangman"},
    {"label": "Return to menu", "rect": pygame.Rect(300, 500, 200, 50), "action": "menu"},
]

    mouse_pos = pygame.mouse.get_pos()
    for button in buttons:
        color = (200, 0, 0) if button["rect"].collidepoint(mouse_pos) else (100, 100, 100)
        pygame.draw.rect(screen, color, button["rect"])

        text_surface = font.render(button["label"], True, (255, 255, 255))
        text_rect = text_surface.get_rect(center=button["rect"].center)
        screen.blit(text_surface, text_rect)

    for event in events:
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                for button in buttons:
                    if button["rect"].collidepoint(event.pos):
                        return button["action"]
    
    return "difficulty_menu"

def word_list_sub_menu(screen, events):
    font = pygame.font.SysFont("Arial", 30)
    buttons = [
    {"label": "Add a word", "rect": pygame.Rect(300, 200, 200, 50), "action": "add_word"},
    {"label": "Delete a word", "rect": pygame.Rect(300, 300, 200, 50), "action": "delete_word"},
    {"label": "Clear list", "rect": pygame.Rect(300, 400, 200, 50), "action": "clear_word"},
    {"label": "Return to menu", "rect": pygame.Rect(300, 500, 200, 50), "action": "menu"},
]

    mouse_pos = pygame.mouse.get_pos()
    for button in buttons:
        color = (200, 0, 0) if button["rect"].collidepoint(mouse_pos) else (100, 100, 100)
        pygame.draw.rect(screen, color, button["rect"])

        text_surface = font.render(button["label"], True, (255, 255, 255))
        text_rect = text_surface.get_rect(center=button["rect"].center)
        screen.blit(text_surface, text_rect)

    for event in events:
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                for button in buttons:
                    if button["rect"].collidepoint(event.pos):
                        return button["action"]
    
    return "word_list_menu"

def score_sub_menu(screen, events):
    font = pygame.font.SysFont("Arial", 30)
    buttons = [
    {"label": "Show score history", "rect": pygame.Rect(300, 200, 200, 50), "action": "show_score"},
    {"label": "Clear history", "rect": pygame.Rect(300, 300, 200, 50), "action": "clear_score"},
    {"label": "Return to menu", "rect": pygame.Rect(300, 400, 200, 50), "action": "menu"},
]

    mouse_pos = pygame.mouse.get_pos()
    for button in buttons:
        color = (200, 0, 0) if button["rect"].collidepoint(mouse_pos) else (100, 100, 100)
        pygame.draw.rect(screen, color, button["rect"])

        text_surface = font.render(button["label"], True, (255, 255, 255))
        text_rect = text_surface.get_rect(center=button["rect"].center)
        screen.blit(text_surface, text_rect)

    for event in events:
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:
                for button in buttons:
                    if button["rect"].collidepoint(event.pos):
                        return button["action"]
    
    return "score_menu"

def win_menu(screen, events, errors):
# Fond semi-transparent ou plein
    screen.fill((200, 255, 200)) # Vert clair
    
    font = pygame.font.SysFont("Arial", 50)
    text = font.render("FÉLICITATIONS !", True, (0, 100, 0))
    screen.blit(text, (250, 150))

    small_font = pygame.font.SysFont("Arial", 30)
    word_text = small_font.render(f"Vous avez seulement {errors} erreurs !", True, (0, 0, 0))
    screen.blit(word_text, (250, 250))

    # Bouton retour
    btn_rect = pygame.Rect(300, 350, 200, 50)
    pygame.draw.rect(screen, (0, 128, 0), btn_rect)
    
    # Texte du bouton
    btn_font = pygame.font.SysFont("Arial", 25)
    btn_text = btn_font.render("RETOUR MENU", True, (255, 255, 255))
    screen.blit(btn_text, (325, 360))
    
    for event in events:
        if event.type == pygame.MOUSEBUTTONDOWN:
            if btn_rect.collidepoint(event.pos):
                return "menu"
                
    return "win"
def loose_menu(screen, events, target_word):
    screen.fill((255, 200, 200)) # Rouge clair
    
    font = pygame.font.SysFont("Arial", 50)
    text = font.render("DOMMAGE...", True, (150, 0, 0))
    screen.blit(text, (280, 150))
    
    # Afficher le mot qu'il fallait trouver
    small_font = pygame.font.SysFont("Arial", 30)
    word_text = small_font.render(f"Le mot était : {target_word}", True, (0, 0, 0))
    screen.blit(word_text, (250, 250))
    
    btn_rect = pygame.Rect(300, 350, 200, 50)
    pygame.draw.rect(screen, (150, 0, 0), btn_rect)
    
    btn_text = small_font.render("REESSAYER", True, (255, 255, 255))
    screen.blit(btn_text, (325, 360))
    
    for event in events:
        if event.type == pygame.MOUSEBUTTONDOWN:
            if btn_rect.collidepoint(event.pos):
                return "menu"
                
    return "loose"