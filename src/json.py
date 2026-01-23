import json

def check_json_created():
    try:
        with open('words.json', 'w') as f:
            word_list = json.load(f)
        
    except:
        clear_word_list()


def clear_word_list():
    with open('words.json', 'w') as f:
        json.dump([], f)