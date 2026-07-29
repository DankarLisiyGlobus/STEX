import os

def load_progs():
    files = os.listdir("programs")
    progs = []
    for file in files:
        if file.split(".")[1] == "py":
            progs.append(file)
    progs = sorted([f for f in files if f.endswith(".py")], key=lambda x: (x in ["exit.py"], x))

    return progs


x_cur = 0
y_cur = 0
p_i = 0
runned = False
progs_loaded = load_progs()
info_label = f"{reg("SYSTEM")} {reg("SYSTEM_VERSION")}"
hello_label = f"Hello, {reg("USERNAME")}"


bgcol = reg("BGCOL")
bgcol2 = reg("BGCOL2")
col = reg("COL")
col2 = reg("COL2")

def sizefile(path:str):
    stat = os.stat(path)
    size = stat[6]
    if size < 1024:
        line = f"{size} B"
    elif size < 1048576 and size >= 1024:
        line = f"{round(size/1024, 2)} KB"
    else:
        line = f"{round(size/1048576, 2)} MB"
    result = line + " "*(80-len(line))
    return result

def start_menu_draw():
    
    clear(bgcol)
    cout(info_label, 40- (len(info_label)//2),0)
    cout(hello_label, 40- (len(hello_label)//2),1)
    draw_rect(0,2*12,640,39*12,col)
    for i, prog in enumerate(progs_loaded):
            line_text = ""
            if len(prog) > 78:
                line_text = prog[0:78]
            else:
                line_text = prog + " "*(78-len(prog))
            if i == p_i:
                cout(line_text, 1, i+3,col = col2, bgcol = bgcol2)
            else:
                cout(line_text, 1, i+3)

start_menu_draw()

while True:
    up, buts = update()
    if not up:
        break

    if "C1W" in buts:
        if p_i > 0:
            p_i -= 1
        else:
            p_i = len(progs_loaded)-1
    elif "C1S" in buts:
        p_i += 1
    elif "C1DOWN" in buts:
        stack.append(progs_loaded[p_i])
        break
    

    p_i = p_i%len(progs_loaded)
    

    for i, prog in enumerate(progs_loaded):
        if i in [p_i-1, p_i, p_i+1, 0, len(progs_loaded)-1]:
            line_text = ""
            if len(prog) > 78:
                line_text = prog[0:78]
            else:
                line_text = prog + " "*(78-len(prog))
            if i == p_i:
                cout(line_text, 1, i+3,col = col2, bgcol = bgcol2)
                cout(sizefile(f"programs/{progs_loaded[i]}"), 0, 39)
            else:
                cout(line_text, 1, i+3)