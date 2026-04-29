# -*- coding: utf-8 -*-
import pygame
from config.settings import *
from utils.utils import draw_text, draw_button, load_image

class MenuScreen:
    def __init__(self, game):
        self.game = game
        self.screen = game.screen
        self.state = "main_menu"
        self.selected_song = 0
        self.hovered_button = None
        
        self.main_buttons = [
            {"text": "开始游戏", "rect": pygame.Rect(300, 250, 200, 60), "action": "select_song"},
            {"text": "退出游戏", "rect": pygame.Rect(300, 350, 200, 60), "action": "quit"}
        ]
        
        self.song_buttons = [
            {"text": "开始", "rect": pygame.Rect(300, 450, 200, 60), "action": "start_game"},
            {"text": "返回", "rect": pygame.Rect(300, 530, 200, 60), "action": "back"}
        ]
        
        try:
            self.background = load_image("background.png")
        except:
            self.background = None
    
    def reset(self, data=None):
        self.state = "main_menu"
        self.selected_song = 0
        self.hovered_button = None
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.game.running = False
            
            elif event.type == pygame.MOUSEMOTION:
                self._check_hover(event.pos)
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    self._handle_click(event.pos)
            
            elif event.type == pygame.KEYDOWN:
                self._handle_keydown(event.key)
    
    def _check_hover(self, pos):
        self.hovered_button = None
        
        if self.state == "main_menu":
            for button in self.main_buttons:
                if button["rect"].collidepoint(pos):
                    self.hovered_button = button["action"]
        elif self.state == "select_song":
            for button in self.song_buttons:
                if button["rect"].collidepoint(pos):
                    self.hovered_button = button["action"]
            
            for i, song in enumerate(SONGS):
                song_rect = pygame.Rect(150, 150 + i * 90, 500, 80)
                if song_rect.collidepoint(pos):
                    self.hovered_button = f"song_{i}"
    
    def _handle_click(self, pos):
        if self.state == "main_menu":
            for button in self.main_buttons:
                if button["rect"].collidepoint(pos):
                    if button["action"] == "select_song":
                        self.state = "select_song"
                    elif button["action"] == "quit":
                        self.game.running = False
        
        elif self.state == "select_song":
            for button in self.song_buttons:
                if button["rect"].collidepoint(pos):
                    if button["action"] == "start_game":
                        selected_song_data = SONGS[self.selected_song]
                        self.game.switch_screen("game", selected_song_data)
                    elif button["action"] == "back":
                        self.state = "main_menu"
            
            for i, song in enumerate(SONGS):
                song_rect = pygame.Rect(150, 150 + i * 90, 500, 80)
                if song_rect.collidepoint(pos):
                    self.selected_song = i
    
    def _handle_keydown(self, key):
        if self.state == "select_song":
            if key == pygame.K_UP:
                self.selected_song = (self.selected_song - 1) % len(SONGS)
            elif key == pygame.K_DOWN:
                self.selected_song = (self.selected_song + 1) % len(SONGS)
            elif key == pygame.K_RETURN:
                selected_song_data = SONGS[self.selected_song]
                self.game.switch_screen("game", selected_song_data)
            elif key == pygame.K_ESCAPE:
                self.state = "main_menu"
    
    def update(self):
        pass
    
    def draw(self):
        if self.background:
            self.screen.blit(self.background, (0, 0))
        else:
            self.screen.fill(COLORS["black"])
        
        if self.state == "main_menu":
            self._draw_main_menu()
        elif self.state == "select_song":
            self._draw_song_select()
    
    def _draw_main_menu(self):
        draw_text(self.screen, "节奏大师", SCREEN_WIDTH // 2, 100, 
                  FONT_SIZE["title"], COLORS["perfect"], center=True)
        
        draw_text(self.screen, "简化版", SCREEN_WIDTH // 2, 160, 
                  FONT_SIZE["subtitle"], COLORS["white"], center=True)
        
        for button in self.main_buttons:
            is_hover = (self.hovered_button == button["action"])
            draw_button(self.screen, button["text"], 
                       button["rect"].x, button["rect"].y, 
                       button["rect"].width, button["rect"].height, is_hover)
        
        draw_text(self.screen, "按键: D F J K", SCREEN_WIDTH // 2, 500, 
                  FONT_SIZE["small"], COLORS["white"], center=True)
    
    def _draw_song_select(self):
        draw_text(self.screen, "选择歌曲", SCREEN_WIDTH // 2, 60, 
                  FONT_SIZE["title"], COLORS["perfect"], center=True)
        
        for i, song in enumerate(SONGS):
            song_rect = pygame.Rect(150, 150 + i * 90, 500, 80)
            
            is_selected = (i == self.selected_song)
            is_hover = (self.hovered_button == f"song_{i}")
            
            if is_selected:
                border_color = COLORS["perfect"]
                fill_color = (60, 60, 80)
            elif is_hover:
                border_color = COLORS["button_hover"]
                fill_color = (50, 50, 70)
            else:
                border_color = COLORS["lane"]
                fill_color = (40, 40, 60)
            
            pygame.draw.rect(self.screen, fill_color, song_rect, border_radius=10)
            pygame.draw.rect(self.screen, border_color, song_rect, 3, border_radius=10)
            
            draw_text(self.screen, song["name"], song_rect.x + 20, song_rect.y + 15, 
                      FONT_SIZE["normal"], COLORS["white"])
            
            draw_text(self.screen, f"艺术家: {song['artist']}", song_rect.x + 20, song_rect.y + 45, 
                      FONT_SIZE["small"], COLORS["white"])
            
            difficulty_color = {
                "简单": COLORS["good"],
                "中等": COLORS["perfect"],
                "困难": COLORS["miss"]
            }.get(song["difficulty"], COLORS["white"])
            
            draw_text(self.screen, song["difficulty"], song_rect.x + song_rect.width - 80, song_rect.y + 25, 
                      FONT_SIZE["small"], difficulty_color)
            
            draw_text(self.screen, f"BPM: {song['bpm']}", song_rect.x + song_rect.width - 80, song_rect.y + 50, 
                      FONT_SIZE["small"], COLORS["white"])
        
        for button in self.song_buttons:
            is_hover = (self.hovered_button == button["action"])
            draw_button(self.screen, button["text"], 
                       button["rect"].x, button["rect"].y, 
                       button["rect"].width, button["rect"].height, is_hover)
