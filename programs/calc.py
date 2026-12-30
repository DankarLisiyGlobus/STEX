
#from kernel_stub import *

keyboard = [
    ["7", "8", "9", "+", "C"],
    ["4", "5", "6", "-", "**"],
    ["1", "2", "3", "*", "//"],
    ["0", ".", "=", "/", "DEL"],
]

selx = 1
sely = 1

label1 = ""
label2 = ""

def draw_keyboard(offset_y: int, offset_x: int, selected_x = None, selected_y = None):
    display.fill(0)
    for y, row in enumerate(keyboard):
        for x, key in enumerate(row):
            if (x, y) != (selected_x, selected_y):
                cout(key, offset_x + x * 2, y + offset_y)
            else:
                cout(key, offset_x + x * 2, y + offset_y, True)

def modal_window():
    cur_b = 0
    butts = [" No ", " Yes "]

    while True:
        up, buts = update()
        if "A" in buts:
            cur_b -= 1
        elif "D" in buts:
            cur_b += 1
        if cur_b < 0:
            cur_b = 1
        elif cur_b > 1:
            cur_b = 1
        for i in range(2):
            if i == cur_b:
                cout(butts[i], 3 + 6 * i, 4, True)
            else:
                cout(butts[i], 3 + 6 * i, 4)
        
        if "OK" in buts:
            break

    return bool(cur_b)

def key_pressed(selx: int, sely: int):
    global label1, label2
    if (selx, sely) == (2, 3):
        try:
            label2 = str(eval(label1))
        except Exception as e:
            label2 = str(e)
        return
    if (selx, sely) == (4, 0):
        label1 = ""
        label2 = ""
        return
    if (selx, sely) == (4, 3):
        label1 = label1[0:-1]
        return
    label1 += keyboard[sely][selx]


draw_keyboard(4, 4, selx, sely)

while True:
    up, buts = update()
    if "MENU" in buts:
        display.fill(0)
        res = modal_window()
        if res:
            break

    draw_keyboard(4, 4, selx, sely)
    cout(label1, 1, 1)
    cout(label2, 1, 2)
    
    if "W" in buts:
        sely -= 1
    elif "S" in buts:
        sely += 1
    elif "A" in buts:
        selx -= 1
    elif "D" in buts:
        selx += 1
    sely = min(3, max(0, sely))
    selx = min(4, max(0, selx))

    if "OK" in buts:
        key_pressed(selx, sely)
