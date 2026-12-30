# prince.py — упрощённый Prince of Persia на 128x64 OLED
# Управление:
#   A/D — бег влево/вправо
#   W   — прыжок (по нажатию)
#   S   — рестарт после смерти
#   Tab — выход в меню

import gc


SCREEN_W = 128
SCREEN_H = 64
GROUND_Y = 56

# Уровень: тайлы с шипами и дверь (в пикселях = tile * 8)
SPIKE_TILES = [4, 7, 8, 11]
DOOR_TILE = 14

# Физика (пиксели за кадр)
GRAVITY = 0.5
JUMP_V = -10.0
RUN_SPEED = 0.5
MAX_FALL = 6.0

PW = 6   # ширина принца
PH = 8   # высота принца

PRINCE = (
    (0,0,1,1,0,0),
    (0,1,1,1,1,0),
    (0,0,1,1,0,0),
    (1,1,1,1,1,1),
    (0,1,1,1,1,0),
    (0,1,0,0,1,0),
    (0,1,0,0,1,0),
    (1,1,0,0,1,1),
)

def draw_sprite(sprite, x, y):
    for j, row in enumerate(sprite):
        for i, v in enumerate(row):
            if v:
                display.pixel(int(x) + i, int(y) + j, 1)

def draw_spike(tile_x):
    x0 = tile_x * 8
    for cx in (x0 + 2, x0 + 5):
        for j in range(6):
            w = j // 2
            for i in range(cx - w, cx + w + 1):
                if 0 <= i < SCREEN_W:
                    display.pixel(i, GROUND_Y - 6 + j, 1)

def draw_door(tile_x):
    x0 = tile_x * 8
    w, h = 8, 20
    y0 = GROUND_Y - h
    for i in range(w):
        display.pixel(x0 + i, y0, 1)
        display.pixel(x0 + i, y0 + h - 1, 1)
    for j in range(h):
        display.pixel(x0, y0 + j, 1)
        display.pixel(x0 + w - 1, y0 + j, 1)
    for i in range(1, w - 1):
        for j in range(1, 6):
            display.pixel(x0 + i, y0 + j, 1)
    display.pixel(x0 + w - 2, y0 + h // 2 + 1, 1)

def draw_floor():
    for x in range(SCREEN_W):
        for y in range(GROUND_Y, SCREEN_H):
            display.pixel(x, y, 1)

def spike_hit(x, y):
    px0, py0 = int(x), int(y)
    px1, py1 = px0 + PW, py0 + PH
    for st in SPIKE_TILES:
        sx = st * 8
        sl, sr = sx + 2, sx + 6
        st_top = GROUND_Y - 3
        if px1 > sl and px0 < sr and py1 > st_top:
            return True
    return False

def door_hit(x, y):
    dx = DOOR_TILE * 8
    px0 = int(x)
    return px0 + PW > dx and px0 < dx + 8

# ─── Состояние игры ───
px = 2.0
py = float(GROUND_Y - PH)
vx = 0.0
vy = 0.0
on_ground = True
dead = False
win = False
death_t = 0
win_t = 0

def reset():
    global px, py, vx, vy, on_ground, dead, win, death_t, win_t
    px = 2.0
    py = float(GROUND_Y - PH)
    vx = 0.0
    vy = 0.0
    on_ground = True
    dead = False
    win = False
    death_t = 0
    win_t = 0

def draw():
    display.fill(0)
    draw_floor()
    for st in SPIKE_TILES:
        draw_spike(st)
    draw_door(DOOR_TILE)
    if not dead or (death_t // 4) % 2 == 0:
        draw_sprite(PRINCE, int(px), int(py))
    if win:
        cout("VICTORY!", 3, 0)
    elif dead:
        cout("DEAD!", 4, 0)
    else:
        cout("A/D=run W=jump", 0, 0)

gc.collect()

# ─── Игровой цикл ───
while True:
    up, buts = update()
    if not up:
        break
    if "MENU" in buts:
        break

    if dead:
        death_t += 1
        if death_t > 30 or "S" in buts:
            reset()
    elif win:
        win_t += 1
        if win_t > 90 or "S" in buts:
            break  # победа → в меню
    else:
        held = get_buttons_pressed()   # удерживаемые (для бега)
        vx = 0.0
        if "A" in held:
            vx = -RUN_SPEED
        elif "D" in held:
            vx = RUN_SPEED

        if "W" in buts and on_ground:   # прыжок по нажатию
            vy = JUMP_V
            on_ground = False

        vy += GRAVITY
        if vy > MAX_FALL:
            vy = MAX_FALL

        nx = px + vx
        if nx < 0:
            nx = 0
        if nx > SCREEN_W - PW:
            nx = SCREEN_W - PW
        px = nx

        py += vy

        if py + PH >= GROUND_Y and vy >= 0:
            py = float(GROUND_Y - PH)
            vy = 0.0
            on_ground = True
        else:
            on_ground = False

        if py > SCREEN_H + 20:
            dead = True
            death_t = 0
        elif spike_hit(px, py):
            dead = True
            death_t = 0
        elif door_hit(px, py):
            win = True
            win_t = 0

    draw()
    display.show()