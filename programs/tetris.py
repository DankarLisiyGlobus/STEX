# programs/tetris.py
import random
import time
#from kernel_stub import *


COLS = 15
ROWS = 12
BLOCK_SIZE = 5
OFFSET_X = 0
OFFSET_Y = 4
MOVE_DELAY_VERT = 500
MOVE_DELAY_HORIZ = 80
FAST_DELAY = 30

SHAPES = [
    [[1, 1, 1, 1]],            # I
    [[1, 1], [1, 1]],          # O
    [[0, 1, 0], [1, 1, 1]],    # T
    [[0, 1, 1], [1, 1, 0]],    # S
    [[1, 1, 0], [0, 1, 1]],    # Z
    [[1, 0, 0], [1, 1, 1]],    # J
    [[0, 0, 1], [1, 1, 1]],    # L
]

piece_queue = []
queue_index = 0

def fill_queue():
    global piece_queue
    while len(piece_queue) < 100:
        piece_queue.append(random.randint(0, 6))

def get_next_piece():
    global queue_index
    if queue_index >= len(piece_queue):
        fill_queue()
    shape_idx = piece_queue[queue_index]
    queue_index += 1
    return SHAPES[shape_idx], shape_idx + 1

fill_queue()

player = {
    "board": [[0]*COLS for _ in range(ROWS)],
    "shape": None, "color": 0,
    "x": 0, "y": 0,
    "score": 0, "over": False,
    "last_drop": get_time(),
    "last_horiz": get_time(),
}

def new_piece(p):
    shape, color = get_next_piece()
    p["shape"] = shape
    p["color"] = color
    p["x"] = COLS // 2 - len(shape[0]) // 2
    p["y"] = 0
    if not can_place(p, p["shape"], p["x"], p["y"]):
        p["over"] = True

def can_place(p, shape, px, py):
    for y, row in enumerate(shape):
        for x, cell in enumerate(row):
            if cell:
                bx, by = px + x, py + y
                if bx < 0 or bx >= COLS or by >= ROWS:
                    return False
                if by >= 0 and p["board"][by][bx]:
                    return False
    return True

def place_piece(p):
    for y, row in enumerate(p["shape"]):
        for x, cell in enumerate(row):
            if cell and p["y"] + y >= 0:
                p["board"][p["y"] + y][p["x"] + x] = p["color"]

def clear_lines(p):
    new_board = []
    cleared = 0
    for row in p["board"]:
        if 0 not in row:
            cleared += 1
        else:
            new_board.append(row)
    p["score"] += cleared * 100
    while len(new_board) < ROWS:
        new_board.insert(0, [0]*COLS)
    p["board"] = new_board

def move(p, dx, dy):
    if can_place(p, p["shape"], p["x"] + dx, p["y"] + dy):
        p["x"] += dx
        p["y"] += dy
        return True
    return False

def rotate(p):
    rotated = [list(row) for row in zip(*reversed(p["shape"]))]
    if can_place(p, rotated, p["x"], p["y"]):
        p["shape"] = rotated

def draw_player(p, offset_x):
    for y in range(ROWS):
        for x in range(COLS):
            if p["board"][y][x]:
                display.rect(offset_x + x*BLOCK_SIZE, OFFSET_Y + y*BLOCK_SIZE,
                          BLOCK_SIZE, BLOCK_SIZE, 1)
                display.rect(offset_x + x*BLOCK_SIZE + 1, OFFSET_Y + y*BLOCK_SIZE + 1,
                          BLOCK_SIZE - 2, BLOCK_SIZE - 2, 0)
                display.pixel(offset_x + x*BLOCK_SIZE + 2, OFFSET_Y + y*BLOCK_SIZE + 2, 1)

    if p["shape"]:
        for y, row in enumerate(p["shape"]):
            for x, cell in enumerate(row):
                if cell:
                    bx, by = p["x"] + x, p["y"] + y
                    if by >= 0:
                        display.rect(offset_x + bx*BLOCK_SIZE, OFFSET_Y + by*BLOCK_SIZE,
                                BLOCK_SIZE, BLOCK_SIZE, 1)
                        display.rect(offset_x + bx*BLOCK_SIZE + 1, OFFSET_Y + by*BLOCK_SIZE + 1,
                                BLOCK_SIZE - 2, BLOCK_SIZE - 2, 0)
                        display.pixel(offset_x + bx*BLOCK_SIZE + 2, OFFSET_Y + by*BLOCK_SIZE + 2, 1)

def draw():
    display.fill(0)
    draw_player(player, OFFSET_X)
    cout(str(player['score']), 10, 0)
    if player["over"]:
        cout("GAME OVER", 3, 1)
    display.show()

# Заставка
display.fill(0)
cout("TETRIS", 0, 3)
cout("W-rot  A/D-move  S-drop", 0, 4)
cout("Press any button", 0, 5)
display.show()

while True:
    up, buts = update()
    if not up:
        break
    if buts:
        time.sleep(0.3)
        break

new_piece(player)
draw()

while not player["over"]:
    up, buts = update()
    if not up:
        break

    pressed = get_buttons_pressed()
    now = get_time()

    if "W" in buts:
        rotate(player)

    if ("A" in pressed) and now - player["last_horiz"] >= MOVE_DELAY_HORIZ:
        move(player, -1, 0)
        player["last_horiz"] = now

    if ("D" in pressed) and now - player["last_horiz"] >= MOVE_DELAY_HORIZ:
        move(player, 1, 0)
        player["last_horiz"] = now

    fast = "S" in pressed
    delay = FAST_DELAY if fast else MOVE_DELAY_VERT

    if now - player["last_drop"] >= delay:
        if not move(player, 0, 1):
            place_piece(player)
            clear_lines(player)
            new_piece(player)
        player["last_drop"] = now

    draw()

# Результаты
display.fill(0)
cout("GAME OVER", 0, 3)
cout(str(player['score']), 0, 4)
cout("Press any button", 0, 5)
display.show()

while True:
    up, buts = update()
    if not up or buts:
        break