import pygame
from settings import WHITE, BLACK, GREY

def draw_keys_effect(screen, rect, is_pressed=False):
    base_color = GREY if not is_pressed else WHITE
    barder_color = BLACK 

    pygame.draw.rect(screen, base_color, rect, border_radius=8)
    pygame.draw.rect(screen, barder_color, rect, 2, border_radius=8)
     
