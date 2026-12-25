# programs/g2048.py
import random, time

SIZE = 4
TS = 80
OX = (640 - SIZE*TS)//2
OY = (480 - SIZE*TS)//2 - 20

TCOL = {0:BLACK, 2:YELLOW, 4:GREEN, 8:CYAN, 16:BLUE, 32:MAGENTA, 64:RED, 128:YELLOW, 256:GREEN, 512:CYAN, 1024:BLUE, 2048:MAGENTA}

board = [[0]*SIZE for _ in range(SIZE)]
score = 0
over = False
won = False

def add():
    e = [(r,c) for r in range(SIZE) for c in range(SIZE) if board[r][c]==0]
    if e:
        r,c = random.choice(e)
        board[r][c] = 2 if random.random()<0.9 else 4

def move(dir):
    global score
    m = False
    
    if dir == 'W':  # Вверх
        for c in range(SIZE):
            col = [board[r][c] for r in range(SIZE) if board[r][c] != 0]
            i = 0
            while i < len(col)-1:
                if col[i] == col[i+1]:
                    col[i] *= 2
                    score += col[i]
                    col.pop(i+1)
                    m = True
                i += 1
            while len(col) < SIZE:
                col.append(0)
            for r in range(SIZE):
                if board[r][c] != col[r]:
                    m = True
                board[r][c] = col[r]
    
    elif dir == 'S':  # Вниз
        for c in range(SIZE):
            col = [board[r][c] for r in range(SIZE-1, -1, -1) if board[r][c] != 0]
            i = 0
            while i < len(col)-1:
                if col[i] == col[i+1]:
                    col[i] *= 2
                    score += col[i]
                    col.pop(i+1)
                    m = True
                i += 1
            while len(col) < SIZE:
                col.append(0)
            col = col[::-1]  # Переворачиваем обратно
            for r in range(SIZE):
                if board[r][c] != col[r]:
                    m = True
                board[r][c] = col[r]
    
    elif dir == 'A':  # Влево
        for r in range(SIZE):
            row = [board[r][c] for c in range(SIZE) if board[r][c] != 0]
            i = 0
            while i < len(row)-1:
                if row[i] == row[i+1]:
                    row[i] *= 2
                    score += row[i]
                    row.pop(i+1)
                    m = True
                i += 1
            while len(row) < SIZE:
                row.append(0)
            if board[r] != row:
                m = True
            board[r] = row
    
    elif dir == 'D':  # Вправо
        for r in range(SIZE):
            row = [board[r][c] for c in range(SIZE-1, -1, -1) if board[r][c] != 0]
            i = 0
            while i < len(row)-1:
                if row[i] == row[i+1]:
                    row[i] *= 2
                    score += row[i]
                    row.pop(i+1)
                    m = True
                i += 1
            while len(row) < SIZE:
                row.append(0)
            row = row[::-1]  # Переворачиваем обратно
            if board[r] != row:
                m = True
            board[r] = row
    
    return m

def check():
    for r in range(SIZE):
        for c in range(SIZE):
            if board[r][c] == 0:
                return False
            if r<SIZE-1 and board[r][c]==board[r+1][c]:
                return False
            if c<SIZE-1 and board[r][c]==board[r][c+1]:
                return False
    return True

def draw():
    clear(BLACK)
    draw_rect(OX-2, OY-2, OX+SIZE*TS+2, OY+SIZE*TS+2, WHITE)
    for r in range(SIZE):
        for c in range(SIZE):
            v = board[r][c]
            x = OX + c*TS
            y = OY + r*TS
            if v:
                fill_rect(x+2, y+2, x+TS-2, y+TS-2, TCOL.get(v, WHITE))
                txt = str(v)
                tx = (x//8) + (TS//16) - len(txt)//2 + 1
                ty = (y//12) + (TS//24)
                cout(txt, tx, ty, BLACK, TCOL.get(v, WHITE))
    cout(f"SCORE:{score}", 1, 0, YELLOW, BLACK)
    if won:
        cout("2048! YOU WIN!", 28, 19, GREEN, BLACK)
    if over:
        cout("GAME OVER", 33, 19, RED, BLACK)

add()
add()
clear(BLACK)
cout("2048", 36, 10, YELLOW, BLACK)
cout("Any button", 31, 12, GREEN, BLACK)
while True:
    up, buts = update()
    if not up: break
    if buts: time.sleep(0.2); break
draw()

while not over and not won:
    up, buts = update()
    if not up: break
    
    m = False
    if "C1W" in buts: m = move('W')
    elif "C1S" in buts: m = move('S')
    elif "C1A" in buts: m = move('A')
    elif "C1D" in buts: m = move('D')
    
    if m:
        add()
        if any(2048 in row for row in board): won = True
        if check(): over = True
    
    draw()
    time.sleep(0.05)

if over or won:
    time.sleep(1)
    while True:
        up, buts = update()
        if not up or buts: break