# programs/tetris.py
import random
import time

# Константы
COLS = 10
ROWS = 20
BLOCK_SIZE = 8
OFFSET_X1 = 40
OFFSET_X2 = 360
OFFSET_Y = 0
MOVE_DELAY_VERT = 0.5
MOVE_DELAY_HORIZ = 0.08
FAST_DELAY = 0.03

SHAPES = [
    [[1, 1, 1, 1]],  # I
    [[1, 1], [1, 1]],  # O
    [[0, 1, 0], [1, 1, 1]],  # T
    [[0, 1, 1], [1, 1, 0]],  # S
    [[1, 1, 0], [0, 1, 1]],  # Z
    [[1, 0, 0], [1, 1, 1]],  # J
    [[0, 0, 1], [1, 1, 1]],  # L
]

COLORS = [BLACK, CYAN, YELLOW, MAGENTA, GREEN, RED, BLUE, WHITE]

# ЕДИНАЯ очередь фигур для обоих игроков
piece_queue = []
queue_index = 0

def fill_queue():
    global piece_queue
    # Генерируем 100 фигур вперёд
    while len(piece_queue) < 100:
        piece_queue.append(random.randint(0, 6))

def get_next_piece():
    global queue_index
    if queue_index >= len(piece_queue):
        fill_queue()
    shape_idx = piece_queue[queue_index]
    queue_index += 1
    return SHAPES[shape_idx], shape_idx + 1  # +1 чтобы цвет 0 не совпадал с BLACK

fill_queue()

# Состояние игроков
players = [
    {"board": [[0]*COLS for _ in range(ROWS)], "shape": None, "color": 0,
     "x": 0, "y": 0, "score": 0, "over": False, "last_drop": time.time(),
     "last_horiz": time.time()},
    {"board": [[0]*COLS for _ in range(ROWS)], "shape": None, "color": 0,
     "x": 0, "y": 0, "score": 0, "over": False, "last_drop": time.time(),
     "last_horiz": time.time()}
]

game_over = False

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
    rotated = list(zip(*reversed(p["shape"])))
    rotated = [list(row) for row in rotated]
    if can_place(p, rotated, p["x"], p["y"]):
        p["shape"] = rotated

def draw_player(p, offset_x):
    draw_rect(offset_x-1, OFFSET_Y-1,
             offset_x+COLS*BLOCK_SIZE+1, OFFSET_Y+ROWS*BLOCK_SIZE+1, WHITE)
    
    for y in range(ROWS):
        for x in range(COLS):
            if p["board"][y][x]:
                col = COLORS[p["board"][y][x]]
                fill_rect(offset_x+x*BLOCK_SIZE, OFFSET_Y+y*BLOCK_SIZE,
                         offset_x+(x+1)*BLOCK_SIZE, OFFSET_Y+(y+1)*BLOCK_SIZE, col)
    
    if p["shape"]:
        for y, row in enumerate(p["shape"]):
            for x, cell in enumerate(row):
                if cell:
                    bx, by = p["x"]+x, p["y"]+y
                    if by >= 0:
                        fill_rect(offset_x+bx*BLOCK_SIZE, OFFSET_Y+by*BLOCK_SIZE,
                                 offset_x+(bx+1)*BLOCK_SIZE, OFFSET_Y+(by+1)*BLOCK_SIZE,
                                 COLORS[p["color"]])

def draw():
    clear(BLACK)
    
    for y in range(OFFSET_Y, OFFSET_Y+ROWS*BLOCK_SIZE, 4):
        setpix(320, y, WHITE)
    
    draw_player(players[0], OFFSET_X1)
    draw_player(players[1], OFFSET_X2)
    
    cout(f"P1: {players[0]['score']}", 2, 0, CYAN, BLACK)
    cout(f"P2: {players[1]['score']}", 72, 0, MAGENTA, BLACK)
    
    if players[0]["over"]:
        cout("DEAD", 3, 1, RED, BLACK)
    if players[1]["over"]:
        cout("DEAD", 73, 1, RED, BLACK)

# Заставка
clear(BLACK)
cout("TETRIS DUEL", 33, 10, YELLOW, BLACK)
cout("P1: W-rot A/D-move S-drop", 20, 14, CYAN, BLACK)
cout("P2: UP-rot L/R-move DOWN-drop", 18, 16, MAGENTA, BLACK)
cout("SAME PIECES FOR BOTH!", 24, 18, GREEN, BLACK)
cout("Press any button", 29, 20, WHITE, BLACK)

while True:
    up, buts = update()
    if not up:
        break
    if buts:
        time.sleep(0.3)
        break

for p in players:
    new_piece(p)
draw()

while not game_over:
    up, buts = update()
    if not up:
        break
    
    pressed = get_buttons_pressed()
    now = time.time()
    
    # Игрок 1: W-вращение, A/D-движение, S-быстрое падение
    p1 = players[0]
    if not p1["over"]:
        if "C1W" in buts:
            rotate(p1)
        
        if ("C1A" in pressed) and now - p1["last_horiz"] >= MOVE_DELAY_HORIZ:
            move(p1, -1, 0)
            p1["last_horiz"] = now
        if ("C1D" in pressed) and now - p1["last_horiz"] >= MOVE_DELAY_HORIZ:
            move(p1, 1, 0)
            p1["last_horiz"] = now
        
        fast = "C1S" in pressed
        delay = FAST_DELAY if fast else MOVE_DELAY_VERT
        
        if now - p1["last_drop"] >= delay:
            if not move(p1, 0, 1):
                place_piece(p1)
                clear_lines(p1)
                new_piece(p1)
            p1["last_drop"] = now
    
    # Игрок 2: UP-вращение, LEFT/RIGHT-движение, DOWN-быстрое падение
    p2 = players[1]
    if not p2["over"]:
        if "C2W" in buts:
            rotate(p2)
        
        if ("C2A" in pressed) and now - p2["last_horiz"] >= MOVE_DELAY_HORIZ:
            move(p2, -1, 0)
            p2["last_horiz"] = now
        if ("C2D" in pressed) and now - p2["last_horiz"] >= MOVE_DELAY_HORIZ:
            move(p2, 1, 0)
            p2["last_horiz"] = now
        
        fast = "C2S" in pressed
        delay = FAST_DELAY if fast else MOVE_DELAY_VERT
        
        if now - p2["last_drop"] >= delay:
            if not move(p2, 0, 1):
                place_piece(p2)
                clear_lines(p2)
                new_piece(p2)
            p2["last_drop"] = now
    
    if players[0]["over"] and players[1]["over"]:
        game_over = True
    
    draw()

# Результаты
clear(BLACK)
s1, s2 = players[0]["score"], players[1]["score"]

if s1 > s2:
    cout("PLAYER 1 WINS!", 30, 18, CYAN, BLACK)
elif s2 > s1:
    cout("PLAYER 2 WINS!", 30, 18, MAGENTA, BLACK)
else:
    cout("DRAW!", 36, 18, YELLOW, BLACK)

cout(f"P1: {s1}  -  P2: {s2}", 30, 20, WHITE, BLACK)
cout("Press any button", 29, 22, GREEN, BLACK)

while True:
    up, buts = update()
    if not up or buts:
        break