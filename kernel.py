import os
import drivers.font_loader
from drivers.VGA import *
from drivers.controllers import *
import reg
import gc

FONT = drivers.font_loader.load_font(f"fonts/{reg.FONT}")

x_cur = 0
y_cur = 0

stack = ["startmenu.py"]

def update():
    global p_i
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            os._exit(0)
    gc.collect()
    buts = get_buttons_down()
    if "C1MENU" in buts:
        stack.clear()
        return False, buts
    pygame.display.flip()
    return True, buts

def std_print(text:str, col = reg.COL, bgcol = reg.BGCOL):
    global x_cur, y_cur
    x_cur, y_cur = print_string(x_cur, y_cur, text, col, bgcol, font = FONT)

def blit_string(text:str, c_x:int, c_y:int, col = reg.COL, bgcol = reg.BGCOL):
    c_x = c_x%80
    c_y = c_y%40
    print_string(c_x, c_y, text, col, bgcol, font = FONT)

def run_program(name:str):
    global x_cur, y_cur
    with open(f"programs/{name}", "r", encoding="utf-8") as f:
        code = f.read()
        f.close()
    x_cur, y_cur = 0, 0  
    fill_screen(reg.BGCOL)
    try:
        exec(code, {"print":std_print,
                    "cout":blit_string,
                     "get_buttons_pressed":get_buttons, 
                     "get_buttons_down":get_buttons_down, 
                     "update":update, "setpix":draw_pix, 
                     "clear":fill_screen, 
                     "draw_rect":draw_rect, 
                     "draw_circle":draw_circle, 
                     "RED":RED, 
                     "BLUE":BLUE, 
                     "GREEN":GREEN, 
                     "WHITE":WHITE, 
                     "BLACK":BLACK, 
                     "CYAN":CYAN, 
                     "YELLOW":YELLOW, 
                     "MAGENTA":MAGENTA,
                     "draw_texture":draw_texture,
                     "load_texture_to_buf":load_texture_to_buf,
                     "reg":reg,
                     "stack":stack,
                     })
    except Exception as e:
        print(e)
    

while True:
    if stack == []:
        stack = ["startmenu.py"]
    print(stack)
    prog = stack.pop(0)
    run_program(prog)
    print(stack)
    