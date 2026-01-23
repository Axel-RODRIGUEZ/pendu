from src import pygame_init
from src import json

def main():
    json.check_json_created()
    pygame_init.init()

if __name__ == "__main__":

    main()