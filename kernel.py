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
    load_CONSTANTS()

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

x_keyboard, y_keyboard = 0, 0

keyboards = [[
    [["`", 1], ["1", 1], ["2", 1], ["3", 1], ["4", 1], ["5", 1], ["6", 1], ["7", 1], ["8", 1], ["9", 1], ["0", 1], ["BACKSPACE", 9]],
    [["TAB", 3], ["q", 1], ["w", 1], ["e", 1], ["r", 1], ["t", 1], ["y", 1], ["u", 1], ["i", 1], ["o", 1], ["p", 1]],
    [["CAPS", 4], ["a", 1], ["s", 1], ["d", 1], ["f", 1], ["g", 1], ["h", 1], ["j", 1], ["k", 1], ["l", 1]],
    [["SHIFT", 5], ["z", 1], ["x", 1], ["c", 1], ["v", 1], ["b", 1], ["n", 1], ["m", 1], ["ENTER", 5]],
    [["RUS", 5], ["SPACE", 9]],
],

[
    [["ё", 1], ["1", 1], ["2", 1], ["3", 1], ["4", 1], ["5", 1], ["6", 1], ["7", 1], ["8", 1], ["9", 1], ["0", 1], ["BACKSPACE", 9]],
    [["TAB", 3], ["й", 1], ["ц", 1], ["у", 1], ["к", 1], ["е", 1], ["н", 1], ["г", 1], ["ш", 1], ["щ", 1], ["з", 1], ["х", 1], ["ъ", 1]],
    [["CAPS", 4], ["ф", 1], ["ы", 1], ["в", 1], ["а", 1], ["п", 1], ["р", 1], ["о", 1], ["л", 1], ["д", 1], ["ж", 1], ["э", 1]],
    [["SHIFT", 5], ["я", 1], ["ч", 1], ["с", 1], ["м", 1], ["и", 1], ["т", 1], ["ь", 1], ["б", 1], ["ю", 1], ["ENTER", 5]],
    [["ENG", 5], ["SPACE", 9]],
]]



stack = [SHELL]
RUN = True

def update():
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            os._exit(0)
    gc.collect()
    buttons_stack = get_buttons_down()
    if "C1MENU" in buttons_stack:
        stack.clear()
        return False, buttons_stack
    pygame.display.flip()
    return True, buttons_stack

def std_print(text:str, end = "", col = None, bgcol = None, font = None):
    global x_cur, y_cur
    if col is None: col = COL
    if bgcol is None: bgcol = BGCOL
    if font is None: font = FONT
    x_cur, y_cur = print_string(x_cur, y_cur, text+end, col, bgcol, font = fonts.get(font, fonts["sys"]))

def blit_string(text:str, c_x:int, c_y:int, col = None, bgcol = None, font = None):
    c_x = c_x % 80
    c_y = c_y % 40
    if col is None: col = COL
    if bgcol is None: bgcol = BGCOL
    if font is None: font = FONT
    print_string(c_x, c_y, text, col, bgcol, font = fonts.get(font, fonts["sys"]))

def run_program(name:str, args = []):
    global x_cur, y_cur, x_keyboard, y_keyboard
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
    x_keyboard, y_keyboard = 0, 0 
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
                     "get_reg_dict":get_reg_dict,
                     "write_reg":write_reg,
                     "stack":stack,
                     "exit":stop_cycle,
                     "keyboard":keyboard,
                     })
    except Exception as e:
        run_program("messagebox.py", ["Error!", str(e), 1])

def stop_cycle():
    global RUN
    RUN = False

def keyboard(buts:list, position_x = 1, position_y = 25, CAPS = False, KEYBOARD = 0):
    global x_keyboard, y_keyboard
    
    keys_pressed = []
    if "C1W" in buts:
        if y_keyboard > 0:
            y_keyboard -= 1
            if x_keyboard >= len(keyboards[KEYBOARD][y_keyboard]):
                x_keyboard = len(keyboards[KEYBOARD][y_keyboard])-1
    elif "C1S" in buts:
        if y_keyboard < 4:
            y_keyboard += 1
            if x_keyboard >= len(keyboards[KEYBOARD][y_keyboard]):
                x_keyboard = len(keyboards[KEYBOARD][y_keyboard])-1
    elif "C1A" in buts:
        if x_keyboard > 0:
            x_keyboard -= 1
    elif "C1D" in buts:
        if x_keyboard < len(keyboards[KEYBOARD][y_keyboard])-1:
            x_keyboard += 1
    elif "C1DOWN" in buts:
        button_text = keyboards[KEYBOARD][y_keyboard][x_keyboard][0] if not CAPS else keyboards[KEYBOARD][y_keyboard][x_keyboard][0].upper()
        keys_pressed.append(button_text)
    
    for yy, line in enumerate(keyboards[KEYBOARD]):
        x = position_x
        for xx, char in enumerate(line):
            if xx == x_keyboard and yy == y_keyboard:
                button_text = char[0] if not CAPS else char[0].upper()
                if xx == len(line)-1:
                    blit_string(f"[{button_text}]",x, position_y + yy*2, bgcol = BGCOL2)
                    blit_string(" "*10,x+len(f"[{button_text}]"), position_y + yy*2)
                else:
                    blit_string(f"[{button_text}]",x, position_y + yy*2, bgcol = BGCOL2)
            else:
                button_text = char[0] if not CAPS else char[0].upper()
                blit_string(f"[{button_text}]         ",x, position_y + yy*2, bgcol = BGCOL)

            x += char[1] + 3
    return keys_pressed
            


while RUN:
    load_CONSTANTS()
    if stack == []:
        stack = [SHELL]
    prog = stack.pop(0)
    run_program(prog)
    