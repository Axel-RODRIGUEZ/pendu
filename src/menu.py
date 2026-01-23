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
    {"label": "Medium", "rect": pygame.Rect(300, 300, 200, 50), "action": "meduim_hangman"},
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