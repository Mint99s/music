# -*- coding: utf-8 -*-
import pygame
import os
from config.settings import *

def load_font(size, font_name=None):
    try:
        if font_name:
            font = pygame.font.SysFont(font_name, size)
        else:
            font = pygame.font.Font(os.path.join(ASSETS_DIR, "fonts", "default.ttf"), size)
    except:
        font = pygame.font.SysFont("simhei, microsoftyahei, arial", size)
    return font

def load_image(filename, convert_alpha=True):
    filepath = os.path.join(ASSETS_DIR, "images", filename)
    if convert_alpha:
        return pygame.image.load(filepath).convert_alpha()
    else:
        return pygame.image.load(filepath).convert()

def draw_text(surface, text, x, y, size, color=COLORS["white"], center=False, right_align=False):
    font = load_font(size)
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect()
    
    if center:
        text_rect.center = (x, y)
        surface.blit(text_surface, text_rect)
    elif right_align:
        text_rect.right = x
        text_rect.y = y
        surface.blit(text_surface, text_rect)
    else:
        surface.blit(text_surface, (x, y))
    return text_rect

def draw_button(surface, text, x, y, width, height, is_hover=False):
    button_color = COLORS["button_hover"] if is_hover else COLORS["button"]
    
    pygame.draw.rect(surface, button_color, (x, y, width, height), border_radius=10)
    pygame.draw.rect(surface, COLORS["white"], (x, y, width, height), 3, border_radius=10)
    
    draw_text(surface, text, x + width // 2, y + height // 2, 
              FONT_SIZE["normal"], COLORS["button_text"], center=True)

def generate_note_pattern(song_data):
    bpm = song_data["bpm"]
    duration = song_data["duration"]
    beats_per_second = bpm / 60
    total_beats = int(duration * beats_per_second)
    
    lead_in_time = 3.0
    
    notes = []
    for beat in range(total_beats):
        if beat % 2 == 0 or beat % 3 == 0:
            lane = beat % LANE_COUNT
            note_time = lead_in_time + (beat / beats_per_second)
            notes.append({
                "lane": lane,
                "time": note_time,
                "hit": False,
                "missed": False
            })
    
    return notes
