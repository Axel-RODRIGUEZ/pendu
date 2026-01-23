import json
import pygame

class TextInput:
    def __init__(self, x, y, width, height, font_size=30):
        self.rect = pygame.Rect(x, y, width, height)
        self.font = pygame.font.SysFont("Arial", font_size)
        self.text = ""
        self.active = True # Pour savoir si on écrit dedans
        self.color = (0, 0, 0) # Texte noir

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_RETURN:
                return self.text # On renvoie le texte quand on appuie sur Entrée
            elif event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1] # Effacer le dernier caractère
            else:
                # On ajoute la lettre seulement si c'est un caractère valide
                if len(event.unicode) > 0 and event.unicode.isprintable():
                    self.text += event.unicode
        return None

    def draw(self, screen):
        # On dessine le cadre du champ de saisie
        pygame.draw.rect(screen, (200, 200, 200), self.rect, 2)
        # On dessine le texte à l'intérieur
        text_surf = self.font.render(self.text, True, self.color)
        screen.blit(text_surf, (self.rect.x + 5, self.rect.y + 10))

def save_json(all_words):
    with open("words.json", "w", encoding="utf-8") as f:
        json.dump(all_words, f, indent=4, ensure_ascii=False)

def add_word(word, all_words):
    word = word.upper().strip()
    length = len(word)
    
    if length <= 5:
        category = "easy"
    elif length <= 9:
        category = "medium"
    else:
        category = "hard"
    
    if word not in all_words[category]:
        all_words[category].append(word)
        save_json(all_words)
        return True
    return False

def delete_word_from_json(word_to_remove, all_words, filepath="src/words.json"):
    found = False
    # On cherche dans chaque catégorie (easy, medium, hard)
    for category in all_words:
        if word_to_remove in all_words[category]:
            all_words[category].remove(word_to_remove)
            found = True
            break # Mot trouvé et supprimé, on peut arrêter la boucle
    
    if found:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(all_words, f, indent=4, ensure_ascii=False)
    return found

def check_json_created():
    try:
        with open('words.json', 'w') as f:
            json.load(f)
        
    except:
        clear_word_list()

def clear_word_list():
    default_data = {
        "easy": ["CHAT", "CHIEN", "ARBRE", "POMME", "LIVRE", "SOLEIL"],
        "medium": ["GUITARE", "VOITURE", "BATEAU", "JARDIN", "MAISON"],
        "hard": ["ALGORITHME", "PHILOSOPHIE", "ASTRONOMIE", "PYTHAGORE"]
    }

    with open('words.json', 'w') as f:
        json.dump(default_data, f, indent=4, ensure_ascii=False)

def load_json():
    with open("words.json", "r", encoding="utf-8") as f:
        all_words = json.load(f)
        return all_words