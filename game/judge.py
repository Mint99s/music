# -*- coding: utf-8 -*-
from config.settings import *

class Judge:
    def __init__(self):
        self.score = 0
        self.combo = 0
        self.max_combo = 0
        self.perfect_count = 0
        self.good_count = 0
        self.miss_count = 0
        self.accuracy = 100.0
    
    def hit_perfect(self):
        self.perfect_count += 1
        self.combo += 1
        self.max_combo = max(self.max_combo, self.combo)
        
        combo_bonus = 1 + (self.combo * COMBO_MULTIPLIER)
        self.score += int(PERFECT_SCORE * combo_bonus)
        
        self._calculate_accuracy()
        return "perfect"
    
    def hit_good(self):
        self.good_count += 1
        self.combo += 1
        self.max_combo = max(self.max_combo, self.combo)
        
        combo_bonus = 1 + (self.combo * COMBO_MULTIPLIER)
        self.score += int(GOOD_SCORE * combo_bonus)
        
        self._calculate_accuracy()
        return "good"
    
    def hit_miss(self):
        self.miss_count += 1
        self.combo = 0
        
        self._calculate_accuracy()
        return "miss"
    
    def _calculate_accuracy(self):
        total_hits = self.perfect_count + self.good_count + self.miss_count
        if total_hits == 0:
            self.accuracy = 100.0
        else:
            perfect_value = self.perfect_count * 1.0
            good_value = self.good_count * 0.5
            total_value = total_hits * 1.0
            
            self.accuracy = ((perfect_value + good_value) / total_value) * 100
    
    def get_rank(self):
        accuracy = self.accuracy
        
        if accuracy >= 95.0:
            return "S"
        elif accuracy >= 90.0:
            return "A"
        elif accuracy >= 80.0:
            return "B"
        elif accuracy >= 70.0:
            return "C"
        else:
            return "D"
    
    def reset(self):
        self.score = 0
        self.combo = 0
        self.max_combo = 0
        self.perfect_count = 0
        self.good_count = 0
        self.miss_count = 0
        self.accuracy = 100.0
