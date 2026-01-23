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

def word_list_sub_menu(screen, events, all_words):
    font = pygame.font.SysFont("Arial", 25)
    # On affiche les 5 derniers mots de chaque catégorie pour voir
    y_offset = 50
    for cat in ["easy", "medium", "hard"]:
        title = font.render(f"{cat.upper()}:", True, (0, 0, 0))
        screen.blit(title, (50, y_offset))
        # On affiche une petite liste de mots
        words_str = ", ".join(all_words[cat][-5:]) # Les 5 derniers
        words_surf = font.render(words_str, True, (100, 100, 100))
        screen.blit(words_surf, (150, y_offset))
        y_offset += 40

    # Tes boutons existants
    buttons = [
        {"label": "Add Word", "rect": pygame.Rect(300, 200, 200, 50), "action": "add_word_mode"},
        {"label": "Delete Word", "rect": pygame.Rect(300, 300, 200, 50), "action": "delete_word_mode"},
        {"label": "Return", "rect": pygame.Rect(300, 400, 200, 50), "action": "menu"},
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
    screen.fill((255, 200, 200))
    
    font = pygame.font.SysFont("Arial", 50)
    text = font.render("DOMMAGE...", True, (150, 0, 0))
    screen.blit(text, (280, 150))
    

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

def add_word_screen(screen, events, input_box):
    screen.fill((245, 245, 245)) 
    font = pygame.font.SysFont("Arial", 30)
    
    title = font.render("Nouveau mot :", True, (50, 50, 50))
    screen.blit(title, (300, 180))

   
    for event in events:
        submitted_text = input_box.handle_event(event)
        if submitted_text:
            return "word_list_menu", submitted_text

    input_box.draw(screen)
    

    help_text = pygame.font.SysFont("Arial", 18).render("Appuyez sur ENTRÉE pour valider", True, (150, 150, 150))
    screen.blit(help_text, (280, 320))

    return "add_word_mode", None

def delete_word_screen(screen, events, all_words):
    screen.fill((255, 230, 230)) # Un fond légèrement rouge pour la suppression
    font = pygame.font.SysFont("Arial", 25)
    title_font = pygame.font.SysFont("Arial", 35, bold=True)
    
    screen.blit(title_font.render("Cliquez sur un mot pour le supprimer", True, (150, 0, 0)), (150, 50))

    word_buttons = []
    y_offset = 120

    for category, words in all_words.items():

        cat_surf = font.render(f"{category.upper()} :", True, (0, 0, 0))
        screen.blit(cat_surf, (50, y_offset))
        
        x_offset = 180

        for word in words[-5:]:
            word_rect = pygame.Rect(x_offset, y_offset - 5, 100, 35)
            word_buttons.append({"word": word, "rect": word_rect})
            

            pygame.draw.rect(screen, (200, 200, 200), word_rect, border_radius=5)
            text_surf = font.render(word, True, (0, 0, 0))
            screen.blit(text_surf, (x_offset + 5, y_offset))
            
            x_offset += 110 
        y_offset += 60


    return_rect = pygame.Rect(300, 500, 200, 50)
    pygame.draw.rect(screen, (100, 100, 100), return_rect)
    screen.blit(font.render("RETOUR", True, (255, 255, 255)), (360, 510))

    for event in events:
        if event.type == pygame.MOUSEBUTTONDOWN:
    
            for btn in word_buttons:
                if btn["rect"].collidepoint(event.pos):
                    return "word_list_menu", btn["word"]
 
            if return_rect.collidepoint(event.pos):
                return "word_list_menu", None

    return "delete_word_mode", None