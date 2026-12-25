import random

GRID_W = 30
GRID_H = 15
MINES_COUNT = 40

grid = []
revealed = []
flags = []
game_over = False
win = False

cur_x = GRID_W // 2
cur_y = GRID_H // 2

RUN = True

def count_adjacent_mines(x, y):
    count = 0
    for dy in range(-1, 2):
        for dx in range(-1, 2):
            nx, ny = x + dx, y + dy
            if 0 <= nx < GRID_W and 0 <= ny < GRID_H:
                if grid[ny][nx] == -1:
                    count += 1
    return count

def reveal_cell(x, y):
    global game_over, win
    if revealed[y][x] or flags[y][x]:
        return
    
    revealed[y][x] = True
    
    if grid[y][x] == -1:
        game_over = True
        return
        
    if grid[y][x] == 0:
        for dy in range(-1, 2):
            for dx in range(-1, 2):
                nx, ny = x + dx, y + dy
                if 0 <= nx < GRID_W and 0 <= ny < GRID_H:
                    if not revealed[ny][nx]:
                        reveal_cell(nx, ny)

def check_win():
    global win
    for y in range(GRID_H):
        for x in range(GRID_W):
            if grid[y][x] != -1 and not revealed[y][x]:
                return False
    win = True
    return True

def new_game():
    global grid, revealed, flags, game_over, win, cur_x, cur_y
    grid = [[0 for _ in range(GRID_W)] for _ in range(GRID_H)]
    revealed = [[False for _ in range(GRID_W)] for _ in range(GRID_H)]
    flags = [[False for _ in range(GRID_W)] for _ in range(GRID_H)]
    game_over = False
    win = False
    cur_x, cur_y = GRID_W // 2, GRID_H // 2
    
    placed = 0
    while placed < MINES_COUNT:
        x = random.randint(0, GRID_W - 1)
        y = random.randint(0, GRID_H - 1)
        if grid[y][x] != -1:
            grid[y][x] = -1
            placed += 1
            
    for y in range(GRID_H):
        for x in range(GRID_W):
            if grid[y][x] != -1:
                grid[y][x] = count_adjacent_mines(x, y)

new_game()

NUM_COLORS = {
    1: CYAN, 2: GREEN, 3: RED, 
    4: MAGENTA, 5: YELLOW, 6: WHITE,
    7: BLUE, 8: BLACK
}

def draw_ui():
    cout(f" Сапёр | {MINES_COUNT} мин | C1-Up/Down-действия ", 0, 0, col=CYAN, bgcol=BLACK)
    cout(" TAB-выход", 0, 39, col=YELLOW, bgcol=BLACK)

def render():
    clear(BLACK)
    draw_ui()
    
    offset_x = 2
    offset_y = 2
    
    for y in range(GRID_H):
        for x in range(GRID_W):
            sx = offset_x + x * 2
            sy = offset_y + y
            
            char_to_print = "[]"
            cell_col = WHITE
            cell_bg = BLUE if (x + y) % 2 == 0 else BLACK
            
            if game_over:
                if grid[y][x] == -1:
                    char_to_print = "MM"
                    cell_col = RED
                elif revealed[y][x] and grid[y][x] > 0:
                    char_to_print = f"{grid[y][x]} "
                    cell_col = NUM_COLORS.get(grid[y][x], WHITE)
                    
            elif win:
                if grid[y][x] == -1:
                    char_to_print = "||"
                    cell_col = GREEN
                elif revealed[y][x] and grid[y][x] > 0:
                    char_to_print = f"{grid[y][x]} "
                    cell_col = NUM_COLORS.get(grid[y][x], WHITE)
                    
            else:
                if flags[y][x]:
                    char_to_print = "||"
                    cell_col = YELLOW
                elif revealed[y][x]:
                    if grid[y][x] == -1:
                        char_to_print = "MM"
                        cell_col = RED
                    elif grid[y][x] > 0:
                        char_to_print = f"{grid[y][x]} "
                        cell_col = NUM_COLORS.get(grid[y][x], WHITE)
                    else:
                        char_to_print = "  "
                
            if x == cur_x and y == cur_y:
                cell_bg = MAGENTA
            
            cout(char_to_print, sx, sy, col=cell_col, bgcol=cell_bg)

# Главный цикл строго по кнопкам C1
while RUN:
    is_running, buttons_pressed = update()
    
    if not is_running:
        break
        
    # Выход через кнопку MENU (TAB)
    if "C1MENU" in buttons_pressed:
        exit()
        
    if not game_over and not win:
        moved = False
        if "C1W" in buttons_pressed: 
            cur_y -= 1; moved = True
        if "C1S" in buttons_pressed: 
            cur_y += 1; moved = True
        if "C1A" in buttons_pressed: 
            cur_x -= 1; moved = True
        if "C1D" in buttons_pressed: 
            cur_x += 1; moved = True
        
        if moved:
            if cur_x < 0: cur_x = 0
            if cur_x >= GRID_W: cur_x = GRID_W - 1
            if cur_y < 0: cur_y = 0
            if cur_y >= GRID_H: cur_y = GRID_H - 1
        
        # Открытие клетки - DOWN (LShift)
        if "C1DOWN" in buttons_pressed:
            reveal_cell(cur_x, cur_y)
            check_win()
            
        # Флаг - UP (CapsLock)
        if "C1UP" in buttons_pressed:
            if not revealed[cur_y][cur_x]:
                flags[cur_y][cur_x] = not flags[cur_y][cur_x]

    render()