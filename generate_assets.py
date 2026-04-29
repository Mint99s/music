# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
import os
import math

ASSETS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
IMAGES_DIR = os.path.join(ASSETS_DIR, "images")
FONTS_DIR = os.path.join(ASSETS_DIR, "fonts")

os.makedirs(IMAGES_DIR, exist_ok=True)
os.makedirs(FONTS_DIR, exist_ok=True)

def create_gradient_background():
    width, height = 800, 600
    image = Image.new('RGB', (width, height), (20, 20, 40))
    draw = ImageDraw.Draw(image)
    
    for y in range(height):
        r = 20 + int(30 * y / height)
        g = 20 + int(40 * y / height)
        b = 40 + int(60 * y / height)
        draw.line([(0, y), (width, y)], fill=(r, g, b))
    
    for _ in range(50):
        x = int(__import__('random').random() * width)
        y = int(__import__('random').random() * height)
        size = int(__import__('random').random() * 3) + 1
        brightness = int(__import__('random').random() * 100) + 100
        draw.ellipse([(x-size, y-size), (x+size, y+size)], fill=(brightness, brightness, brightness))
    
    image.save(os.path.join(IMAGES_DIR, "background.png"))
    print("已生成 background.png")

def create_note_images():
    colors = [
        (255, 100, 100),
        (100, 255, 100),
        (100, 100, 255),
        (255, 255, 100)
    ]
    
    for i, color in enumerate(colors):
        width, height = 100, 50
        image = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        
        draw.rounded_rectangle([(5, 5), (width-5, height-5)], radius=10, fill=color, outline=(255, 255, 255), width=3)
        
        try:
            font = ImageFont.truetype("arial.ttf", 24)
        except:
            font = ImageFont.load_default()
        
        draw.text((width//2, height//2), "♪", fill=(255, 255, 255), font=font, anchor="mm")
        
        image.save(os.path.join(IMAGES_DIR, f"note_{i}.png"))
        print(f"已生成 note_{i}.png")

def create_judgment_line():
    width, height = 500, 10
    image = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    draw.line([(0, 5), (width, 5)], fill=(255, 215, 0), width=6)
    draw.line([(0, 5), (width, 5)], fill=(255, 255, 255), width=2)
    
    for i in range(5):
        x = i * (width // 4)
        draw.ellipse([(x-8, 5-8), (x+8, 5+8)], fill=(255, 215, 0), outline=(255, 255, 255), width=2)
    
    image.save(os.path.join(IMAGES_DIR, "judgment_line.png"))
    print("已生成 judgment_line.png")

def create_button_images():
    states = ["normal", "hover"]
    
    for state in states:
        width, height = 200, 60
        image = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        
        if state == "normal":
            fill_color = (70, 130, 180)
        else:
            fill_color = (100, 160, 210)
        
        draw.rounded_rectangle([(0, 0), (width-1, height-1)], radius=15, fill=fill_color, outline=(255, 255, 255), width=3)
        
        image.save(os.path.join(IMAGES_DIR, f"button_{state}.png"))
        print(f"已生成 button_{state}.png")

def create_key_images():
    keys = ["D", "F", "J", "K"]
    colors = [
        (255, 100, 100),
        (100, 255, 100),
        (100, 100, 255),
        (255, 255, 100)
    ]
    
    for i, (key, color) in enumerate(zip(keys, colors)):
        width, height = 100, 50
        image = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        
        draw.rounded_rectangle([(5, 5), (width-5, height-5)], radius=10, fill=color, outline=(255, 255, 255), width=3)
        
        try:
            font = ImageFont.truetype("arial.ttf", 28)
        except:
            font = ImageFont.load_default()
        
        draw.text((width//2, height//2), key, fill=(255, 255, 255), font=font, anchor="mm")
        
        image.save(os.path.join(IMAGES_DIR, f"key_{i}.png"))
        print(f"已生成 key_{i}.png")

def create_lane_background():
    width, height = 500, 600
    image = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    lane_width = width // 4
    
    for i in range(4):
        x = i * lane_width
        if i % 2 == 0:
            fill_color = (40, 40, 60)
        else:
            fill_color = (50, 50, 70)
        
        draw.rectangle([(x, 0), (x + lane_width, height)], fill=fill_color)
        draw.line([(x, 0), (x, height)], fill=(100, 100, 120), width=2)
    
    draw.line([(width-1, 0), (width-1, height)], fill=(100, 100, 120), width=2)
    
    image.save(os.path.join(IMAGES_DIR, "lane_background.png"))
    print("已生成 lane_background.png")

def create_hit_effects():
    effects = ["perfect", "good", "miss"]
    colors = {
        "perfect": (255, 215, 0),
        "good": (0, 255, 127),
        "miss": (255, 69, 0)
    }
    
    for effect in effects:
        width, height = 200, 80
        image = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(image)
        
        try:
            font = ImageFont.truetype("arial.ttf", 36)
        except:
            font = ImageFont.load_default()
        
        text = effect.upper()
        draw.text((width//2, height//2), text, fill=colors[effect], font=font, anchor="mm", stroke_width=2, stroke_fill=(255, 255, 255))
        
        image.save(os.path.join(IMAGES_DIR, f"effect_{effect}.png"))
        print(f"已生成 effect_{effect}.png")

def create_combo_effect():
    width, height = 200, 80
    image = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    try:
        font = ImageFont.truetype("arial.ttf", 48)
    except:
        font = ImageFont.load_default()
    
    draw.text((width//2, height//2), "COMBO", fill=(255, 105, 180), font=font, anchor="mm", stroke_width=2, stroke_fill=(255, 255, 255))
    
    image.save(os.path.join(IMAGES_DIR, "effect_combo.png"))
    print("已生成 effect_combo.png")

if __name__ == "__main__":
    print("开始生成游戏素材...")
    create_gradient_background()
    create_note_images()
    create_judgment_line()
    create_button_images()
    create_key_images()
    create_lane_background()
    create_hit_effects()
    create_combo_effect()
    print("所有素材生成完成！")
