from pygame import Rect
from effects import draw_keys_effect

def create_key_rects(num_keys, key_width=100, key_height=250, start_x=50, start_y=100):
    rects=[]
    for i in range(num_keys):
        x = start_x +i *key_width
        rects.append(Rect(x, start_x, key_width, key_height))
    return rects

def draw_keys(screen, keys_rects, pressed_key):
    for i , rect in enumerate(keys_rects):
        is_pressed = i in pressed_key
        draw_keys_effect(screen, rect, is_pressed)
