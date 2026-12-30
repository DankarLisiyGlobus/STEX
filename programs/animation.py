#from kernel_stub import *
import os

def natural_key(name):
    parts = []
    num = ""
    for ch in name:
        if ch.isdigit():
            num += ch
        else:
            if num:
                parts.append(int(num))
                num = ""
            parts.append(ch)
    if num:
        parts.append(int(num))
    return parts

display.fill(0)
display.show()
frames = []
files = os.listdir("frames3")
files.sort(key = natural_key)
for i, file in enumerate(files):
    with open(f"frames3/{file}", "rb") as file:
        data = file.read()
    frames.append(bytearray(data))
    print(i, len(files))
    cout("                ", 0, 0)
    cout(str(round(i / len(files), 2)), 0, 0)
    display.show()

def draw_frame(i):
    display.fill(0)
    data = frames[i % len(frames)]
    cur_color = 0
    idx = 0
    for byte in data:
        if byte == 255:              # маркер: строка начинается с чёрного
            cur_color = 0
        elif byte == 254:            # маркер: строка начинается с белого
            cur_color = 1
        else:
            if cur_color:
                x1 = idx % 128
                y1 = idx // 128
                x2 = x1 + byte - 1
                if x2 > 127:
                    x2 = 127
                display.line(x1, y1, x2, y1, cur_color)
            idx += byte
            cur_color ^= 1           # ← вот это забылось, ключевая правка

run, buts = update()

old_time = 0
dt = 0
timer = 0
cur_frame = 0
started = False
draw_frame(0)
cout(" Pause ", 4, 3)

while run:
    run, buts = update()
    if "OK" in buts:
        started = not started
        if not started:
            cout(" Pause ", 4, 3)
    if started:
        draw_frame(cur_frame)
        cur_frame += 1
        cur_frame %= len(frames)
    if "A" in buts:
        cur_frame -= 10
        cur_frame = max(0, cur_frame)
        cout("-10", 0, 3)
    if "D" in buts:
        cur_frame += 10
        cout("+10", 13, 3)
    display.show()
    

