# -*- coding: utf-8 -*-
import pygame
from config.settings import *
from utils.utils import draw_text, draw_button, load_image

class ResultScreen:
    def __init__(self, game):
        self.game = game
        self.screen = game.screen
        self.result_data = None
        self.hovered_button = None
        
        self.buttons = [
            {"text": "再来一次", "rect": pygame.Rect(150, 500, 200, 60), "action": "retry"},
            {"text": "返回菜单", "rect": pygame.Rect(450, 500, 200, 60), "action": "menu"}
        ]
        
        try:
            self.background = load_image("background.png")
        except:
            self.background = None
    
    def reset(self, data=None):
        self.result_data = data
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
        for button in self.buttons:
            if button["rect"].collidepoint(pos):
                self.hovered_button = button["action"]
    
    def _handle_click(self, pos):
        for button in self.buttons:
            if button["rect"].collidepoint(pos):
                if button["action"] == "retry":
                    if self.result_data and "song" in self.result_data:
                        self.game.switch_screen("game", self.result_data["song"])
                elif button["action"] == "menu":
                    self.game.switch_screen("menu")
    
    def _handle_keydown(self, key):
        if key == pygame.K_RETURN or key == pygame.K_r:
            if self.result_data and "song" in self.result_data:
                self.game.switch_screen("game", self.result_data["song"])
        elif key == pygame.K_ESCAPE or key == pygame.K_m:
            self.game.switch_screen("menu")
    
    def update(self):
        pass
    
    def draw(self):
        if self.background:
            self.screen.blit(self.background, (0, 0))
        else:
            self.screen.fill(COLORS["black"])
        
        draw_text(self.screen, "游戏结算", SCREEN_WIDTH // 2, 50, 
                  FONT_SIZE["title"], COLORS["perfect"], center=True)
        
        if self.result_data:
            self._draw_result_details()
        else:
            draw_text(self.screen, "暂无数据", SCREEN_WIDTH // 2, 200, 
                      FONT_SIZE["subtitle"], COLORS["white"], center=True)
        
        for button in self.buttons:
            is_hover = (self.hovered_button == button["action"])
            draw_button(self.screen, button["text"], 
                       button["rect"].x, button["rect"].y, 
                       button["rect"].width, button["rect"].height, is_hover)
    
    def _draw_result_details(self):
        data = self.result_data
        
        song_name = data.get("song", {}).get("name", "未知歌曲")
        draw_text(self.screen, song_name, SCREEN_WIDTH // 2, 100, 
                  FONT_SIZE["normal"], COLORS["white"], center=True)
        
        rank = data.get("rank", "D")
        rank_colors = {
            "S": COLORS["perfect"],
            "A": (100, 200, 255),
            "B": (100, 255, 100),
            "C": (255, 200, 100),
            "D": COLORS["miss"]
        }
        rank_color = rank_colors.get(rank, COLORS["white"])
        
        rank_x = SCREEN_WIDTH // 2
        rank_y = 160
        
        pygame.draw.circle(self.screen, rank_color, (rank_x, rank_y), 60)
        pygame.draw.circle(self.screen, COLORS["white"], (rank_x, rank_y), 60, 3)
        
        draw_text(self.screen, rank, rank_x, rank_y, 
                  FONT_SIZE["title"], COLORS["black"], center=True)
        
        score = data.get("score", 0)
        draw_text(self.screen, "总分", 200, 280, 
                  FONT_SIZE["normal"], COLORS["white"])
        draw_text(self.screen, f"{score:,}", 500, 280, 
                  FONT_SIZE["subtitle"], COLORS["perfect"])
        
        accuracy = data.get("accuracy", 0)
        draw_text(self.screen, "准确率", 200, 330, 
                  FONT_SIZE["normal"], COLORS["white"])
        draw_text(self.screen, f"{accuracy:.2f}%", 500, 330, 
                  FONT_SIZE["subtitle"], COLORS["good"])
        
        max_combo = data.get("max_combo", 0)
        draw_text(self.screen, "最大连击", 200, 380, 
                  FONT_SIZE["normal"], COLORS["white"])
        draw_text(self.screen, f"{max_combo}", 500, 380, 
                  FONT_SIZE["subtitle"], COLORS["combo"])
        
        separator_y = 430
        pygame.draw.line(self.screen, (100, 100, 120), 
                        (150, separator_y), (650, separator_y), 2)
        
        perfect = data.get("perfect", 0)
        draw_text(self.screen, "Perfect", 180, 455, 
                  FONT_SIZE["normal"], COLORS["perfect"])
        draw_text(self.screen, f"{perfect}", 280, 455, 
                  FONT_SIZE["normal"], COLORS["white"])
        
        good = data.get("good", 0)
        draw_text(self.screen, "Good", 380, 455, 
                  FONT_SIZE["normal"], COLORS["good"])
        draw_text(self.screen, f"{good}", 450, 455, 
                  FONT_SIZE["normal"], COLORS["white"])
        
        miss = data.get("miss", 0)
        draw_text(self.screen, "Miss", 530, 455, 
                  FONT_SIZE["normal"], COLORS["miss"])
        draw_text(self.screen, f"{miss}", 590, 455, 
                  FONT_SIZE["normal"], COLORS["white"])
        
        draw_text(self.screen, "按 R 重试 | 按 M 返回菜单", SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30, 
                  FONT_SIZE["small"], COLORS["white"], center=True)
