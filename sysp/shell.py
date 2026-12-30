#from kernel_stub import *
import os

class Folder(str):
    def __new__(cls, name, data):
        obj = super().__new__(cls, name)   # ← вот тут задаётся строка
        obj.data = data
        return obj

    def append(self, el):
        self.data.append(el)

    def get_items(self):
        return self.data

def load_progs():
    files = os.listdir("programs")
    result = []

    for file in files:
        mode = os.stat(f"programs/{file}")[0]
        is_dir = (mode & 0o170000) == 0o040000
        if is_dir:
            result.append(Folder(">" + file, []))
            files_in = os.listdir(f"programs/{file}")
            for file in files_in:
                if file.endswith(".py"):
                    result[-1].append(file)
        else:
            if file.endswith(".py"):
                result.append(file)
    result = sorted(
        result,
        key=lambda x: (not isinstance(x, Folder), x in ["exit.py"], x)
    )
    return result

x_cur = 0
y_cur = 0
p_i = 0
runned = False
progs_loaded = load_progs()
info_label = "RPOS alpha 3.1"
folder = ""
WIDTH = 15


def sizefile(path:str):
    stat = os.stat(path)
    size = stat[6]
    if size < 1024:
        line = f"{size} B"
    elif size < 1048576:
        line = f"{round(size/1024, 2)} KB"
    else:
        line = f"{round(size/1048576, 2)} MB"
    return fit_line(line, WIDTH)

def fit_line(text, width):
    """Обрезает строку до width и добивает справа пробелами."""
    if len(text) > width:
        text = text[:width]
    else:
        text = text + " " * (width - len(text))
    return text

def start_menu_draw():
    display.fill(0)
    cout(info_label, 0, 0)

def redraw_list():
    start_menu_draw()
    start_i = max(p_i - 2, 0)
    for i in range(start_i, start_i + 6):
        if folder == "":
            if i >= len(progs_loaded):
                continue
            prog = progs_loaded[i]
            if not isinstance(prog, Folder):
                scri = i - start_i
                line_text = fit_line(prog, WIDTH)
                if i == p_i:
                    cout(line_text, 1, scri+1, invers=True)
                    cout(sizefile(f"programs/{progs_loaded[i]}"), 0, 7)
                else:
                    cout(line_text, 1, scri+1)
            else:
                scri = i - start_i
                line_text = fit_line(prog, WIDTH)
                if i == p_i:
                    cout(line_text, 1, scri+1, invers=True)
                    cout("FOLDER", 0, 7)
                else:
                    cout(line_text, 1, scri+1)
        else:
            cout(f"FOLDER {folder}", 1, 0)

redraw_list()

while True:
    up, buts = update()
    if not up:
        break

    if "W" in buts:
        if p_i > 0:
            p_i -= 1
        else:
            p_i = len(progs_loaded) - 1
    elif "S" in buts:
        p_i += 1
    elif "OK" in buts:
        if not isinstance(progs_loaded[p_i], Folder):
            stack.append(progs_loaded[p_i])
        else:
            folder = progs_loaded[p_i]
        break
    elif "A" in buts:
        if folder != "":
            folder = ""
            p_i = 0

    p_i = p_i % len(progs_loaded)

    redraw_list()