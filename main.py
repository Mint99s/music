# -*- coding: utf-8 -*-
import pygame
import sys
from config.settings import *
from screens.menu import MenuScreen
from screens.game import GameScreen
from screens.result import ResultScreen

class Game:
    def __init__(self):
        pygame.init()
        pygame.mixer.init()
        
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption(GAME_TITLE)
        self.clock = pygame.time.Clock()
        
        self.screens = {
            "menu": MenuScreen(self),
            "game": GameScreen(self),
            "result": ResultScreen(self)
        }
        
        self.current_screen = "menu"
        self.running = True
        
    def run(self):
        while self.running:
            self.screens[self.current_screen].handle_events()
            self.screens[self.current_screen].update()
            self.screens[self.current_screen].draw()
            pygame.display.flip()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()
    
    def switch_screen(self, screen_name, data=None):
        self.current_screen = screen_name
        self.screens[screen_name].reset(data)

if __name__ == "__main__":
    game = Game()
    game.run()
