import json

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