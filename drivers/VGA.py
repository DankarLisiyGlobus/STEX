import pygame
import os


pygame.init()

HEIGHT_S = 480*2
WIDTH_S = 640*2

HEIGHT = 480
WIDTH = 640


screen = pygame.display.set_mode((WIDTH_S, HEIGHT_S))
tex_buf = []

def load_texture_to_bytes():
    pass

def load_texture_to_buf(texture:bytearray|bytes):
    if  len(texture) != 128:
        return False
    if len(tex_buf) >= 32:
        return False

    tex_buf.append(texture)
    
def is_printable_ascii(value: int) -> bool:
    return 32 <= value <= 126



def draw_pix(x: int, y: int, col: int):
    screen.set_at((x*2,y*2), colors[col])
    screen.set_at((x*2+1,y*2), colors[col])
    screen.set_at((x*2,y*2+1), colors[col])
    screen.set_at((x*2+1,y*2+1), colors[col])

def fill_screen(col: int):
    screen.fill(colors[col])

def fill_rect(x1: int, y1: int, x2: int, y2: int, col: int):
    left = min(x1, x2)
    right = max(x1, x2)
    top = min(y1, y2)
    bottom = max(y1, y2)
    
    left = max(0, left)
    right = min(WIDTH, right)
    top = max(0, top)
    bottom = min(HEIGHT, bottom)
    
    for y in range(top, bottom):
        for x in range(left, right):
            draw_pix(x,y,col)

def draw_rect(x1: int, y1: int, x2: int, y2: int, col: int):
    left = min(x1, x2)
    right = max(x1, x2)
    top = min(y1, y2)
    bottom = max(y1, y2)
    
    left = max(0, left)
    right = min(WIDTH, right)
    top = max(0, top)
    bottom = min(HEIGHT, bottom)
    
    for x in range(left, right):
        draw_pix(x, top, col)
        draw_pix(x, bottom - 1, col)
    
    for y in range(top, bottom):
        draw_pix(left, y, col)
        draw_pix(right - 1, y, col)

def draw_circle(x: int, y: int, r: int, color: int):
    cx = x
    cy = y
    radius = r
    
    for dx in range(-radius, radius + 1):
        for dy in range(-radius, radius + 1):
            if dx*dx + dy*dy <= radius*radius:
                px = cx + dx
                py = cy + dy
                if 0 <= px < WIDTH and 0 <= py < HEIGHT:
                    draw_pix(px, py, color)

RED     = 0b001
GREEN   = 0b010
BLUE    = 0b100
YELLOW  = 0b011
BLACK   = 0b000
WHITE   = 0b111
CYAN    = 0b110
MAGENTA = 0b101

def draw_char(x: int, y: int, char: str, color = WHITE, bg_color = BLACK, font = {}):
    """
    Рисует символ из шрифта 8x12 на экране
    
    Args:
        x: координата X верхнего левого угла
        y: координата Y верхнего левого угла
        char: символ для отображения
        color: цвет символа (индекс из палитры)
        bg_color: цвет фона (если None, фон не закрашивается)
    """
    if char not in font.keys():
        return 
    font_data = font[char]
    for row in range(12):  
        byte_data = font_data[row]
        for col in range(8):  
            if byte_data & (0x80 >> col):
                draw_pix(x + col, y + row, color)
            else:
                draw_pix(x + col, y + row, bg_color)

def print_string(x_cur:int, y_cur:int, text:str, color = WHITE, bg_color = BLACK, font = {}):
    x_cur = x_cur%80
    y_cur = y_cur%40

    if len(text) > 80-x_cur:
        text = text[0:80-x_cur]
    for char in text:
        if char == "\n":
            x_cur = 0
            y_cur += 1
            continue
        y_cur = y_cur%40
        draw_char(x_cur*8, y_cur*12, char, color, bg_color, font)
        x_cur += 1
    return x_cur, y_cur

def draw_texture(x:int, y:int, texture:int):
    pass

colors = {
    0b001: (255, 0, 0),    # RED
    0b010: (0, 255, 0),    # GREEN
    0b100: (0, 0, 255),    # BLUE - исправлено
    0b011: (255, 255, 0),  # YELLOW
    0b000: (0, 0, 0),      # BLACK
    0b111: (255, 255, 255),# WHITE
    0b110: (0, 255, 255),  # CYAN
    0b101: (255, 0, 255),  # MAGENTA
}

clock = pygame.time.Clock()

