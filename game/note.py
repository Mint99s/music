# -*- coding: utf-8 -*-
import pygame
from config.settings import *
from utils.utils import load_image

class Note:
    def __init__(self, lane, target_time):
        self.lane = lane
        self.target_time = target_time
        self.x = LANES[lane] + (LANE_WIDTH - NOTE_WIDTH) // 2
        self.y = -NOTE_HEIGHT
        self.hit = False
        self.missed = False
        self.visible = True
        
        try:
            self.image = load_image(f"note_{lane}.png")
        except:
            self.image = None
        
        self.speed = NOTE_SPEED
    
    def update(self, current_time, bpm):
        if self.hit or self.missed:
            return
        
        time_until_target = self.target_time - current_time
        pixels_per_second = bpm * 2
        self.y = JUDGMENT_LINE_Y - (time_until_target * pixels_per_second)
    
    def draw(self, screen):
        if not self.visible:
            return
        
        if self.hit or self.missed:
            return
        
        if self.image:
            screen.blit(self.image, (self.x, self.y))
        else:
            pygame.draw.rect(screen, (200, 200, 200), (self.x, self.y, NOTE_WIDTH, NOTE_HEIGHT))
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, NOTE_WIDTH, NOTE_HEIGHT)
    
    def is_in_hit_window(self, current_time):
        if self.hit or self.missed:
            return False
        
        time_diff = abs(current_time - self.target_time)
        return time_diff <= MISS_RANGE
    
    def get_hit_quality(self, current_time):
        if self.hit or self.missed:
            return None
        
        time_diff = abs(current_time - self.target_time)
        
        if time_diff <= PERFECT_RANGE:
            return "perfect"
        elif time_diff <= GOOD_RANGE:
            return "good"
        else:
            return None
