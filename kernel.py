import os
import drivers.font_loader
from drivers.VGA import *
from drivers.controllers import *
import gc
import json




def get_reg_dict():
    with open("reg.json", "r") as f:
        reg_dict = json.load(f)
        f.close()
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
    with open("reg.json", "w") as f:
        json.dump(reg_dict, f)
        f.close()

def load_CONSTANTS():
    global COL, COL2, BGCOL, BGCOL2, FONT, SHELL
    COL = read_reg("COL")
    COL2 = read_reg("COL2")
    BGCOL = read_reg("BGCOL")
    BGCOL2 = read_reg("BGCOL2")
    FONT = read_reg("FONT")
    SHELL = read_reg("SHELL")

COL = read_reg("COL")
COL2 = read_reg("COL2")
BGCOL = read_reg("BGCOL")
BGCOL2 = read_reg("BGCOL2")
FONT = read_reg("FONT")
SHELL = read_reg("SHELL")

fonts = {
    "sys":  drivers.font_loader.load_font("fonts/sys.bin"),
    "sys_bold":  drivers.font_loader.load_font("fonts/sys_bold.bin"),
}

x_cur = 0
y_cur = 0

stack = [SHELL]
RUN = True

def update():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            stop_cycle()
    gc.collect()
    buttons_stack = get_buttons_down()
    if "C1MENU" in buttons_stack:
        stack.clear()
        return False, buttons_stack
    pygame.display.flip()
    return True, buttons_stack

def std_print(text:str, col = COL, bgcol = BGCOL, font = FONT):
    global x_cur, y_cur
    x_cur, y_cur = print_string(x_cur, y_cur, text, col, bgcol, font = fonts.get(font, fonts["sys"]))

def blit_string(text:str, c_x:int, c_y:int, col = COL, bgcol = BGCOL, font = FONT):
    c_x = c_x%80
    c_y = c_y%40
    print_string(c_x, c_y, text, col, bgcol, font = fonts.get(font, fonts["sys"]))

def run_program(name:str, args = []):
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
    tex_buf.clear()
    fill_screen(BGCOL)
    try:
        exec(code, { "args":args,
                     "print":std_print,
                     "cout":blit_string,
                     "get_buttons_pressed":get_buttons, 
                     "get_buttons_down":get_buttons_down, 
                     "update":update, 
                     "setpix":draw_pix, 
                     "clear":fill_screen, 
                     "draw_rect":draw_rect, 
                     "draw_circle":draw_circle, 
                     "fill_rect":fill_rect,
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
                     "exit":stop_cycle,
                     })
    except Exception as e:
        run_program("messagebox.py", ["Error!", str(e), 1])

def stop_cycle():
    global RUN
    RUN = False

while RUN:
    load_CONSTANTS()
    if stack == []:
        stack = [SHELL]
    prog = stack.pop(0)
    run_program(prog)
    