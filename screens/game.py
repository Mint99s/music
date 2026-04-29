# -*- coding: utf-8 -*-
import pygame
import time
from config.settings import *
from utils.utils import draw_text, load_image, generate_note_pattern
from game.note import Note
from game.judge import Judge

class GameScreen:
    def __init__(self, game):
        self.game = game
        self.screen = game.screen
        self.judge = Judge()
        
        self.notes = []
        self.current_time = 0
        self.start_time = 0
        self.song_data = None
        self.note_pattern = []
        self.note_index = 0
        self.game_over = False
        self.paused = False
        
        self.active_lanes = [False] * LANE_COUNT
        self.hit_effects = []
        self.combo_effect = None
        
        self.countdown_started = False
        self.countdown_value = 3
        self.countdown_elapsed = 0
        self.is_countdown = True
        
        self.key_images = []
        self.judgment_line_image = None
        self.lane_background = None
        self.background = None
        
        self._load_images()
    
    def _load_images(self):
        for i in range(LANE_COUNT):
            try:
                img = load_image(f"key_{i}.png")
                self.key_images.append(img)
            except:
                self.key_images.append(None)
        
        try:
            self.judgment_line_image = load_image("judgment_line.png")
        except:
            self.judgment_line_image = None
        
        try:
            self.lane_background = load_image("lane_background.png")
        except:
            self.lane_background = None
        
        try:
            self.background = load_image("background.png")
        except:
            self.background = None
    
    def reset(self, data=None):
        self.song_data = data
        if data:
            self.note_pattern = generate_note_pattern(data)
        else:
            self.note_pattern = generate_note_pattern(SONGS[0])
        
        self.notes = []
        self.note_index = 0
        self.current_time = 0
        self.start_time = time.time()
        self.game_over = False
        self.paused = False
        self.judge.reset()
        self.active_lanes = [False] * LANE_COUNT
        self.hit_effects = []
        self.combo_effect = None
        
        self.countdown_started = False
        self.countdown_value = 3
        self.countdown_elapsed = 0
        self.is_countdown = True
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.game.running = False
            
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if not self.is_countdown:
                        self.paused = not self.paused
                elif not self.paused and not self.game_over and not self.is_countdown:
                    self._handle_key_press(event.key)
            
            elif event.type == pygame.KEYUP:
                self._handle_key_release(event.key)
    
    def _handle_key_press(self, key):
        for i, game_key in enumerate(KEYS):
            if key == game_key:
                self.active_lanes[i] = True
                self._check_note_hit(i)
                break
    
    def _handle_key_release(self, key):
        for i, game_key in enumerate(KEYS):
            if key == game_key:
                self.active_lanes[i] = False
                break
    
    def _check_note_hit(self, lane):
        note_to_hit = None
        best_quality = None
        
        for note in self.notes:
            if note.lane == lane and not note.hit and not note.missed:
                if note.is_in_hit_window(self.current_time):
                    hit_quality = note.get_hit_quality(self.current_time)
                    
                    if hit_quality == "perfect":
                        note_to_hit = note
                        best_quality = "perfect"
                        break
                    elif hit_quality == "good" and best_quality != "perfect":
                        note_to_hit = note
                        best_quality = "good"
        
        if note_to_hit and best_quality:
            note_to_hit.hit = True
            
            if best_quality == "perfect":
                self.judge.hit_perfect()
                self._add_hit_effect("perfect", lane)
            elif best_quality == "good":
                self.judge.hit_good()
                self._add_hit_effect("good", lane)
            
            self._add_combo_effect()
    
    def _add_hit_effect(self, effect_type, lane):
        x = LANES[lane] + LANE_WIDTH // 2
        y = JUDGMENT_LINE_Y - 50
        
        self.hit_effects.append({
            "type": effect_type,
            "x": x,
            "y": y,
            "start_time": self.current_time,
            "duration": 0.5
        })
    
    def _add_combo_effect(self):
        if self.judge.combo >= 5:
            self.combo_effect = {
                "combo": self.judge.combo,
                "start_time": self.current_time,
                "duration": 0.8
            }
    
    def update(self):
        if self.paused or self.game_over:
            return
        
        if self.is_countdown:
            self._update_countdown()
            return
        
        self.current_time = time.time() - self.start_time
        
        self._spawn_notes()
        
        for note in self.notes:
            note.update(self.current_time, self.song_data["bpm"] if self.song_data else 120)
            
            if not note.missed and not note.hit:
                time_diff = self.current_time - note.target_time
                if time_diff > MISS_RANGE:
                    note.missed = True
                    self.judge.hit_miss()
                    self._add_hit_effect("miss", note.lane)
                
                if note.y > SCREEN_HEIGHT + NOTE_HEIGHT:
                    note.missed = True
                    self.judge.hit_miss()
                    self._add_hit_effect("miss", note.lane)
        
        self.hit_effects = [
            effect for effect in self.hit_effects
            if self.current_time - effect["start_time"] < effect["duration"]
        ]
        
        if self.combo_effect:
            if self.current_time - self.combo_effect["start_time"] > self.combo_effect["duration"]:
                self.combo_effect = None
        
        all_spawned = self.note_index >= len(self.note_pattern)
        all_processed = all(note.hit or note.missed for note in self.notes)
        
        if all_spawned and all_processed:
            self.game_over = True
            self._end_game()
    
    def _update_countdown(self):
        if not self.countdown_started:
            self.countdown_started = True
            self.countdown_elapsed = 0
            self.countdown_start_time = time.time()
        
        elapsed = time.time() - self.countdown_start_time
        
        if elapsed >= 1.0:
            self.countdown_value -= 1
            self.countdown_start_time = time.time()
            
            if self.countdown_value <= 0:
                self.is_countdown = False
                self.start_time = time.time()
    
    def _spawn_notes(self):
        while self.note_index < len(self.note_pattern):
            note_data = self.note_pattern[self.note_index]
            
            if self.current_time >= note_data["time"] - 3.0:
                note = Note(note_data["lane"], note_data["time"])
                self.notes.append(note)
                self.note_index += 1
            else:
                break
    
    def _end_game(self):
        result_data = {
            "score": self.judge.score,
            "max_combo": self.judge.max_combo,
            "perfect": self.judge.perfect_count,
            "good": self.judge.good_count,
            "miss": self.judge.miss_count,
            "accuracy": self.judge.accuracy,
            "rank": self.judge.get_rank(),
            "song": self.song_data
        }
        self.game.switch_screen("result", result_data)
    
    def draw(self):
        if self.background:
            self.screen.blit(self.background, (0, 0))
        else:
            self.screen.fill(COLORS["black"])
        
        if self.lane_background:
            lane_x = (SCREEN_WIDTH - self.lane_background.get_width()) // 2
            self.screen.blit(self.lane_background, (lane_x, 0))
        else:
            self._draw_lanes_manual()
        
        self._draw_judgment_line()
        self._draw_keys()
        
        for note in self.notes:
            note.draw(self.screen)
        
        self._draw_hit_effects()
        self._draw_combo_effect()
        self._draw_hud()
        
        if self.is_countdown:
            self._draw_countdown()
        
        if self.paused:
            self._draw_pause_overlay()
    
    def _draw_countdown(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 120))
        self.screen.blit(overlay, (0, 0))
        
        if self.countdown_value > 0:
            countdown_text = str(self.countdown_value)
            countdown_size = FONT_SIZE["title"] * 2
        else:
            countdown_text = "开始!"
            countdown_size = FONT_SIZE["title"]
        
        draw_text(self.screen, countdown_text, SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2,
                  countdown_size, COLORS["perfect"], center=True)
        
        draw_text(self.screen, "准备...", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 80,
                  FONT_SIZE["normal"], COLORS["white"], center=True)
    
    def _draw_lanes_manual(self):
        for i in range(LANE_COUNT):
            lane_x = LANES[i]
            if i % 2 == 0:
                color = (40, 40, 60)
            else:
                color = (50, 50, 70)
            
            pygame.draw.rect(self.screen, color, (lane_x, 0, LANE_WIDTH, SCREEN_HEIGHT))
            pygame.draw.line(self.screen, (100, 100, 120), (lane_x, 0), (lane_x, SCREEN_HEIGHT), 2)
        
        pygame.draw.line(self.screen, (100, 100, 120), 
                        (LANES[-1] + LANE_WIDTH, 0), 
                        (LANES[-1] + LANE_WIDTH, SCREEN_HEIGHT), 2)
    
    def _draw_judgment_line(self):
        if self.judgment_line_image:
            line_x = (SCREEN_WIDTH - self.judgment_line_image.get_width()) // 2
            self.screen.blit(self.judgment_line_image, (line_x, JUDGMENT_LINE_Y - 5))
        else:
            line_width = LANE_COUNT * LANE_WIDTH
            line_x = LANES[0]
            pygame.draw.line(self.screen, COLORS["judgment_line"], 
                            (line_x, JUDGMENT_LINE_Y), 
                            (line_x + line_width, JUDGMENT_LINE_Y), 6)
            pygame.draw.line(self.screen, COLORS["white"], 
                            (line_x, JUDGMENT_LINE_Y), 
                            (line_x + line_width, JUDGMENT_LINE_Y), 2)
    
    def _draw_keys(self):
        for i in range(LANE_COUNT):
            x = LANES[i] + (LANE_WIDTH - NOTE_WIDTH) // 2
            y = JUDGMENT_LINE_Y + 10
            
            if self.active_lanes[i]:
                color = COLORS["lane_active"]
            else:
                color = COLORS["lane"]
            
            if self.key_images[i] and not self.active_lanes[i]:
                self.screen.blit(self.key_images[i], (x, y))
            else:
                pygame.draw.rect(self.screen, color, (x, y, NOTE_WIDTH, NOTE_HEIGHT), border_radius=10)
                draw_text(self.screen, KEY_LABELS[i], x + NOTE_WIDTH // 2, y + NOTE_HEIGHT // 2,
                          FONT_SIZE["normal"], COLORS["white"], center=True)
    
    def _draw_hit_effects(self):
        for effect in self.hit_effects:
            elapsed = self.current_time - effect["start_time"]
            progress = elapsed / effect["duration"]
            
            alpha = int(255 * (1 - progress))
            y_offset = int(-50 * progress)
            
            colors = {
                "perfect": COLORS["perfect"],
                "good": COLORS["good"],
                "miss": COLORS["miss"]
            }
            
            color = colors.get(effect["type"], COLORS["white"])
            text = effect["type"].upper()
            
            draw_text(self.screen, text, effect["x"], effect["y"] + y_offset,
                      FONT_SIZE["judgment"], color, center=True)
    
    def _draw_combo_effect(self):
        if self.combo_effect:
            elapsed = self.current_time - self.combo_effect["start_time"]
            progress = elapsed / self.combo_effect["duration"]
            
            alpha = int(255 * (1 - progress))
            y_offset = int(-30 * progress)
            scale = 1 + 0.2 * progress
            
            x = SCREEN_WIDTH // 2
            y = 150 + y_offset
            
            draw_text(self.screen, f"{self.combo_effect['combo']} COMBO", 
                      x, y, FONT_SIZE["title"], COLORS["combo"], center=True)
    
    def _draw_hud(self):
        draw_text(self.screen, "分数", 20, 20, FONT_SIZE["small"], COLORS["white"])
        draw_text(self.screen, f"{self.judge.score:,}", 20, 45, FONT_SIZE["subtitle"], COLORS["perfect"])
        
        draw_text(self.screen, "连击", 20, 90, FONT_SIZE["small"], COLORS["white"])
        draw_text(self.screen, f"{self.judge.combo}", 20, 115, FONT_SIZE["normal"], COLORS["combo"])
        
        draw_text(self.screen, "准确率", 20, 160, FONT_SIZE["small"], COLORS["white"])
        draw_text(self.screen, f"{self.judge.accuracy:.2f}%", 20, 185, FONT_SIZE["normal"], COLORS["good"])
        
        song_name = self.song_data["name"] if self.song_data else "未知"
        draw_text(self.screen, song_name, SCREEN_WIDTH - 20, 20, 
                  FONT_SIZE["normal"], COLORS["white"], right_align=True)
        
        draw_text(self.screen, f"P: {self.judge.perfect_count}  G: {self.judge.good_count}  M: {self.judge.miss_count}",
                  SCREEN_WIDTH - 20, 50, FONT_SIZE["small"], COLORS["white"], right_align=True)
        
        if not self.is_countdown:
            draw_text(self.screen, "按 ESC 暂停", SCREEN_WIDTH // 2, SCREEN_HEIGHT - 30, 
                      FONT_SIZE["small"], COLORS["white"], center=True)
    
    def _draw_pause_overlay(self):
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 180))
        self.screen.blit(overlay, (0, 0))
        
        draw_text(self.screen, "游戏暂停", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50,
                  FONT_SIZE["title"], COLORS["white"], center=True)
        
        draw_text(self.screen, "按 ESC 继续", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20,
                  FONT_SIZE["normal"], COLORS["white"], center=True)
        
        draw_text(self.screen, "按 ESC 两次返回菜单", SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60,
                  FONT_SIZE["small"], COLORS["white"], center=True)
