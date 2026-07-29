import os
import drivers.font_loader
from drivers.VGA import *
from drivers.controllers import *
import gc
import json

def get_reg_dict():
    with open("reg.json", "r") as f:
        reg_dict = json.load(f)
        f.read()
    return reg_dict

def read_reg(param:str):
    reg_dict = get_reg_dict()
    return reg_dict.get(param)

def write_reg(param:str, type_value:str, value):
    reg_dict = get_reg_dict()
    if type_value == "int":
        if type(reg_dict.get(param)) == int:
            reg_dict[param] = value
    elif type_value == "str":
        if type(reg_dict.get(param)) == str:
            reg_dict[param] = value


COL = read_reg("COL")
COL2 = read_reg("COL2")
BGCOL = read_reg("BGCOL")
BGCOL2 = read_reg("BGCOL2")
FONT = read_reg("FONT")

fonts = {
    "sys":  drivers.font_loader.load_font("fonts/sys.bin"),
    "sys_bold":  drivers.font_loader.load_font("fonts/sys_bold.bin"),
}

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

def std_print(text:str, col = COL, bgcol = BGCOL, font = FONT):
    global x_cur, y_cur
    x_cur, y_cur = print_string(x_cur, y_cur, text, col, bgcol, font = fonts[font])

def blit_string(text:str, c_x:int, c_y:int, col = COL, bgcol = BGCOL, font = FONT):
    c_x = c_x%80
    c_y = c_y%40
    print_string(c_x, c_y, text, col, bgcol, font = fonts[font])

def run_program(name:str):
    global x_cur, y_cur
    if os.path.exists(f"programs/{name}"):
        with open(f"programs/{name}", "r", encoding="utf-8") as f:
            code = f.read()
            f.close()
    elif os.path.exists(f"sysp/{name}"):
        with open(f"sysp/{name}", "r", encoding="utf-8") as f:
                    code = f.read()
                    f.close()
    else:
        return
    x_cur, y_cur = 0, 0  
    fill_screen(BGCOL)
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
                     "reg":read_reg,
                     "write_reg":write_reg,
                     "stack":stack,
                     })
    except Exception as e:
        print(e)
    

while True:
    COL = read_reg("COL")
    COL2 = read_reg("COL2")
    BGCOL = read_reg("BGCOL")
    BGCOL2 = read_reg("BGCOL2")
    FONT = read_reg("FONT")
    if stack == []:
        stack = ["startmenu.py"]
    prog = stack.pop(0)
    run_program(prog)
    