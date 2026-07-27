import os
import drivers.font_loader
from drivers.VGA import *
from drivers.controllers import *
import reg
import gc

FONT = drivers.font_loader.load_font(f"fonts/{reg.FONT}")


def load_progs():
    files = os.listdir("programs")
    progs = []
    for file in files:
        if file.split(".")[1] == "py":
            progs.append(file)
    progs.sort()
    return progs

x_cur = 0
y_cur = 0
p_i = 0
runned = False
progs_loaded = load_progs()
hello_label = f"Hello, {reg.USERNAME}"

def update():
    global p_i
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            os._exit(0)
    gc.collect()
    buts = get_buttons_down()
    if "C1W" in buts:
        if p_i > 0:
            p_i -= 1
        else:
            p_i = len(progs_loaded)-1
    elif "C1S" in buts:
        p_i += 1
    elif "C1DOWN" in buts:
        if not runned:
            run_program(progs_loaded[p_i])
    elif "C1MENU" in buts:
        return False
    pygame.display.flip()
    return True

def std_print(text:str, col = reg.COL, bgcol = reg.BGCOL):
    global x_cur, y_cur
    x_cur, y_cur = print_string(x_cur, y_cur, text, col, bgcol, font = FONT)

def blit_string(text:str, c_x:int, c_y:int, col = reg.COL, bgcol = reg.BGCOL):
    c_x = c_x%80
    c_y = c_y%40
    print_string(c_x, c_y, text, col, bgcol, font = FONT)

def run_program(name:str):
    global x_cur, y_cur, runned, progs_loaded,p_i
    runned = True
    with open(f"programs/{name}", "r", encoding="utf-8") as f:
        code = f.read()
        f.close()
    x_cur, y_cur = 0, 0  
    fill_screen(reg.BGCOL)
    try:
        exec(code, {"print":std_print, "cout":blit_string, "get_buttons_pressed":get_buttons, "get_buttons_down":get_buttons_down, "update":update, "setpix":draw_pix, "clear":fill_screen, "draw_rect":draw_rect, "draw_circle":draw_circle, "RED":RED, "BLUE":BLUE, "GREEN":GREEN, "WHITE":WHITE, "BLACK":BLACK, "CYAN":CYAN, "YELLOW":YELLOW, "MAGENTA":MAGENTA})
    except:
        pass
    p_i = 0

    start_menu_draw()
    progs_loaded = load_progs()
    runned = False
    

def start_menu_draw():
    fill_screen(reg.BGCOL)
    blit_string(hello_label, 40- (len(hello_label)//2),1)
    draw_rect(0,2*12,640,39*12,reg.COL)
    for i, prog in enumerate(progs_loaded):
            line_text = ""
            if len(prog) > 78:
                line_text = prog[0:78]
            else:
                line_text = prog + " "*(78-len(prog))
            if i == p_i:
                blit_string(line_text, 1, i+3,col = reg.COL2, bgcol = reg.BGCOL2)
            else:
                blit_string(line_text, 1, i+3)

def sizefile(path:str):
    stat = os.stat(path)
    size = stat[6]
    if size < 1024:
        line = f"{size} B"
    elif size < 1048576 and size >= 1024:
        line = f"{round(size/1024, 3)} KB"
    else:
        line = f"{round(size/1048576, 3)} MB"
    result = line + " "*(80-len(line))
    return result

start_menu_draw()


while True:
    update()
    p_i = p_i%len(progs_loaded)

    for i, prog in enumerate(progs_loaded):
        if i in [p_i-1, p_i, p_i+1, 0, len(progs_loaded)-1]:
            line_text = ""
            if len(prog) > 78:
                line_text = prog[0:78]
            else:
                line_text = prog + " "*(78-len(prog))
            if i == p_i:
                blit_string(line_text, 1, i+3,col = reg.COL2, bgcol = reg.BGCOL2)
                blit_string(sizefile(f"programs/{progs_loaded[i]}"), 0, 39)
            else:
                blit_string(line_text, 1, i+3)
    