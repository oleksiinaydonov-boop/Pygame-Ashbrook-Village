# ============================================
# Ashbrook Village
# Version 1.0
#
# A medieval village management game built
# while learning Python and Pygame.
#
# Features:
# - View villagers
# - Add villagers
# - Search villagers
# - Village treasury
# - JSON save/load
# - Keyboard navigation
#
# Created by Oleksii Naydonov
# ============================================

import os
import sys

def resource_path(relative_path):
    """Get absolute path to resource, works for development and PyInstaller. """
    try:
        base_path = sys._MEIPASS
    except AttributeError:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)


import json

import pygame

pygame.init()

pygame.mixer.init()

from pathlib import Path

pygame.mixer.music.load(resource_path("Music/menu_music.mp3"))

pygame.mixer.music.set_volume(0.3) # 30% volume
pygame.mixer.music.play(-1) # loop forever

select_sound = pygame.mixer.Sound(resource_path("Sounds/select_sound.wav"))
return_sound = pygame.mixer.Sound(resource_path("Sounds/return_sound.wav"))
esc_sound = pygame.mixer.Sound(resource_path("Sounds/esc_sound.wav"))

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Ashbrook Village v1.0")

font = pygame.font.Font(None, 36)

title = font.render("ASHBROOK VILLAGE", True, (255, 255, 255)) # The text, anti-aliasing (smooth edges), # white

menu_items = [

    "View Villagers",
    "Add Villager",
    "Search Villagers",
    "View Treasury",
    "Quit"
]

menu_width = 0

for item in menu_items:
    text = font.render(item, True, (255, 255, 255))

    if text.get_width() > menu_width:
        menu_width = text.get_width()


start_x = (800 - menu_width) // 2

running = True

def draw_menu():
    
    title_rect = title.get_rect(center=(400,50))
    screen.blit(title, title_rect)
    
    y = 140
    
    for i, item in enumerate(menu_items):
    
            if i == selected:
                colour = (255, 215, 0) #Gold
            else:
                colour = (255, 255, 255) #White
    
            text = font.render(item, True, colour)
            screen.blit(text, (start_x, y))
    
            y += 40


treasury = 250

def draw_treasury():

    title = font.render("Village Treasury", True, (255, 255, 255))
    gold = font.render(f"You have {treasury} gold.", True, (255, 215, 0))

    title_rect = title.get_rect(center=(400, 120))
    gold_rect = gold.get_rect(center=(400, 200))

    screen.blit(title, title_rect)
    screen.blit(gold, gold_rect)


# Determine where to save villagers
if getattr(sys, "frozen", False):
    # Running as an EXE
    villagers_file = os.path.join(
        os.path.dirname(sys.executable),
        "villagers.json"
    )
else:
    # Running from Python
    villagers_file = "villagers.json"


# Create save file if it doesn't exist
if not os.path.exists(villagers_file):
    with open(resource_path("Villagers.json"), "r") as file:
        villagers = json.load(file)

    with open(villagers_file, "w") as file:
        json.dump(villagers, file, indent=4)


# Load villagers
with open(villagers_file, "r") as file:
    villagers = json.load(file)


def save_villagers():
    with open(villagers_file, "w") as file:
        json.dump(villagers, file, indent=4)


def draw_view_villagers():
    title = font.render("Village Residents", True, (255, 255, 255))
    title_rect = title.get_rect(center=(400,80))
    screen.blit(title, title_rect)

    y = 150

    for villager in villagers:
        text = f"Name: {villager['name']} - Job: {villager['job']} - Age: {villager['age']}"
        line = font.render(text, True, (255, 255, 255))
        screen.blit(line, (150, y))

        y += 40


villager_search_input = ""
villager_search_result = ""

def draw_search_villagers():

    label_x = 220
    input_x = 340

    y = 180

    title = font.render("Village Records", True, (255, 255, 255))
    title_rect = title.get_rect(center=(400,80))
    screen.blit(title, title_rect)

    villager_search_title = font.render("Name: ", True, (255, 255, 255))
    screen.blit(villager_search_title, (label_x, y))
    villager_search_text = font.render(villager_search_input, True, (255, 255, 255))
    screen.blit(villager_search_text, (input_x, y))

    y += 40

    result_surface = font.render(villager_search_result, True, (255, 255, 255))
    screen.blit(result_surface, (input_x, y))

def search_villagers():

    for villager in villagers:
        if villager_search_input.lower() == villager["name"].lower():

            return (
                f"Job: {villager['job']} | "
                f"Age: {villager['age']}"
                )

    return "Villager not found. "


def draw_add_villager():

    label_x = 220
    input_x = 340

    y = 180

    if active_field == "name":
        name_label = "> Name: "
    else:
        name_label = "Name: "

    if active_field == "job":
        job_label = "> Job: "
    else:
        job_label = "Job: "

    if active_field == "age":
        age_label = "> Age: "
    else:
        age_label = "Age: "
    
    title = font.render("Add a Villager", True, (255, 255, 255))
    title_rect = title.get_rect(center=(400,80))
    screen.blit(title, title_rect)

    name_title = font.render(name_label, True, (255, 255, 255))
    screen.blit(name_title, (label_x, y))
    name_text = font.render(name_input, True, (255, 255, 255))
    screen.blit(name_text, (input_x, y))

    y += 50

    job_title = font.render(job_label, True, (255, 255, 255))
    screen.blit(job_title, (label_x, y))
    job_text = font.render(job_input, True, (255, 255, 255))
    screen.blit(job_text, (input_x, y))

    y += 50

    age_title = font.render(age_label, True, (255, 255, 255))
    screen.blit(age_title, (label_x, y))
    age_text = font.render(age_input, True, (255, 255, 255))
    screen.blit(age_text, (input_x, y))

    y += 50


name_input = ""
job_input = ""
age_input = ""

active_field = "name"

game_state = "menu"

selected = 0

while running:

    screen.fill((35, 25, 10))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            if game_state == "search_villager":

                if event.unicode.isprintable():
                    villager_search_input += event.unicode

                elif event.key == pygame.K_BACKSPACE:
                    villager_search_input = villager_search_input[:-1]

            if game_state == "add_villager":

                if event.unicode.isprintable():

                    if active_field == "name":
                        name_input += event.unicode

                    elif active_field == "job":
                        job_input += event.unicode

                    elif active_field == "age":
                        age_input += event.unicode

                elif event.key == pygame.K_BACKSPACE:

                    if active_field == "name":
                        name_input = name_input[:-1]

                    elif active_field == "job":
                        job_input = job_input[:-1]

                    elif active_field == "age":
                        age_input = age_input[:-1]


            if event.key == pygame.K_RETURN:

                if game_state == "search_villager":
                    return_sound.play()
                    villager_search_result = search_villagers()
                    

                elif game_state == "menu" and selected == 0:
                    return_sound.play()
                    game_state = "view_villagers"

                elif game_state == "menu" and selected == 1:
                    return_sound.play()
                    game_state = "add_villager"

                elif game_state == "add_villager":
                    return_sound.play()
                    if active_field == "name":
                        active_field = "job"

                    elif active_field == "job":
                        active_field = "age"

                    elif active_field == "age":

                        if name_input and job_input and age_input:

                            villagers.append({
                                "name": name_input,
                                "job": job_input,
                                "age": int(age_input)
                            })
                            save_villagers()
                            name_input = ""
                            job_input = ""
                            age_input = ""
                            active_field = "name"
                            game_state = "menu"

                elif game_state == "menu" and selected == 2:
                    return_sound.play()
                    game_state = "search_villager"


                elif game_state == "menu" and selected == 3:
                    return_sound.play()
                    game_state = "treasury"

                elif game_state == "menu" and selected == 4:
                    return_sound.play()
                    running = False


            if event.key == pygame.K_ESCAPE:
                if game_state == "treasury":
                    esc_sound.play()
                    game_state = "menu"

                elif game_state == "view_villagers":
                    esc_sound.play()
                    game_state = "menu"

                elif game_state == "add_villager":
                    esc_sound.play()
                    name_input = ""
                    job_input = ""
                    age_input = ""
                    game_state = "menu"

                elif game_state == "search_villager":
                    esc_sound.play()
                    villager_search_input = ""
                    villager_search_result = ""
                    game_state = "menu"  


            if game_state == "menu":
             if event.key == pygame.K_DOWN:
                    selected = (selected + 1) % len(menu_items)
                    select_sound.play()

            if game_state == "menu":
                if event.key == pygame.K_UP:
                    selected = (selected - 1) % len(menu_items)
                    select_sound.play()

    if game_state == "menu":
        draw_menu()

    elif game_state == "view_villagers":
        draw_view_villagers()

    elif game_state == "add_villager":
        draw_add_villager()

    elif game_state == "treasury":
        draw_treasury()

    elif game_state == "search_villager":
        draw_search_villagers()

    pygame.display.flip()

pygame.quit()
