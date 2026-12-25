import os

def load_progs():
    files = os.listdir("programs")
    progs = sorted([f for f in files if f.endswith(".py")],
                   key=lambda x: (x in ["exit.py"], x))
    return progs


x_cur = 0
y_cur = 0
p_i = 0
runned = False
progs_loaded = load_progs()
progs_loaded = progs_loaded[0:4]
info_label = "RPOS alpha 3.0"
WIDTH = 15          # 15 символов + 1 отступ = 16 в строке


def sizefile(path:str):
    stat = os.stat(path)
    size = stat[6]
    if size < 1024:
        line = f"{size} B"
    elif size < 1048576:
        line = f"{round(size/1024, 2)} KB"
    else:
        line = f"{round(size/1048576, 2)} MB"
    return line[:WIDTH].ljust(WIDTH)

def start_menu_draw():
    display.fill(0)
    cout(info_label, 0, 0)
    for i, prog in enumerate(progs_loaded):
        line_text = prog[:WIDTH].ljust(WIDTH)
        if i == p_i:
            cout(line_text, 1, i+1, invers=True)
        else:
            cout(line_text, 1, i+1)

def redraw_list():
    for i, prog in enumerate(progs_loaded):
        line_text = prog[:WIDTH].ljust(WIDTH)
        if i == p_i:
            cout(line_text, 1, i+1, invers=True)
            cout(sizefile(f"programs/{progs_loaded[i]}"), 0, 7)
        else:
            cout(line_text, 1, i+1)


start_menu_draw()

while True:
    up, buts = update()
    if not up:
        break

    if "C1W" in buts:
        if p_i > 0:
            p_i -= 1
        else:
            p_i = len(progs_loaded) - 1
    elif "C1S" in buts:
        p_i += 1
    elif "C1DOWN" in buts:
        stack.append(progs_loaded[p_i])
        break

    p_i = p_i % len(progs_loaded)

    redraw_list()