# programs/pong.py
import random
import time

PADDLE_H = 10
BALL_SPEED = 0.01  # секунд между кадрами

p1_y = 16
p2_y = 16
ball_x = 40.0  # float для плавности
ball_y = 20.0
ball_dx = 1
ball_dy = 1
score1 = 0
score2 = 0
game_over = False
last_move = time.time()

def reset_ball():
    global ball_x, ball_y, ball_dx, ball_dy
    ball_x = 40.0
    ball_y = 20.0
    ball_dx = random.choice([-1, 1])
    ball_dy = random.choice([-1, 1])

def draw():
    clear(BLACK)
    
    # Счёт
    cout(f"{score1}", 35, 0, CYAN, BLACK)
    cout(f"{score2}", 45, 0, MAGENTA, BLACK)
    
    # Центральная линия
    for y in range(2, 38):
        setpix(320, y*12+6, WHITE)
    
    # Ракетка 1 (левая)
    fill_rect(8, int(p1_y)*12, 16, int(p1_y+PADDLE_H)*12, CYAN)
    
    # Ракетка 2 (правая)
    fill_rect(632, int(p2_y)*12, 640, int(p2_y+PADDLE_H)*12, MAGENTA)
    
    # Мяч
    bx = int(ball_x)
    by = int(ball_y)
    fill_rect(bx*8, by*12, bx*8+8, by*12+12, YELLOW)

def move():
    global ball_x, ball_y, ball_dx, ball_dy
    global p1_y, p2_y, score1, score2, game_over
    
    # Плавное движение
    ball_x += ball_dx * 0.5
    ball_y += ball_dy * 0.5
    
    # Отскок от верхней/нижней стен
    if ball_y <= 2:
        ball_y = 2
        ball_dy = -ball_dy
    elif ball_y >= 37:
        ball_y = 37
        ball_dy = -ball_dy
    
    # Отскок от левой ракетки
    if ball_x <= 2 and p1_y <= ball_y <= p1_y+PADDLE_H:
        ball_x = 2
        ball_dx = -ball_dx
    
    # Отскок от правой ракетки
    if ball_x >= 77 and p2_y <= ball_y <= p2_y+PADDLE_H:
        ball_x = 77
        ball_dx = -ball_dx
    
    # Гол
    if ball_x < 0:
        score2 += 1
        reset_ball()
    elif ball_x > 79:
        score1 += 1
        reset_ball()
    
    # Победа
    if score1 >= 5 or score2 >= 5:
        game_over = True

# Заставка
clear(BLACK)
cout("PONG", 36, 10, YELLOW, BLACK)
cout("Player 1: W/S", 30, 14, CYAN, BLACK)
cout("Player 2: UP/DOWN", 28, 15, MAGENTA, BLACK)
cout("First to 5 wins!", 28, 17, WHITE, BLACK)
cout("Press any button", 29, 20, GREEN, BLACK)
draw_rect(0, 0, 640, 480, WHITE)

# Ждём нажатия
while True:
    up, buts = update()
    if not up:
        break
    if buts:
        time.sleep(0.3)  # анти-дребезг
        break

# Игровой цикл
while not game_over:
    up, buts = update()
    if not up:
        break
    
    # Управление — get_buttons_pressed для удержания
    pressed = get_buttons_pressed()
    
    # Игрок 1: W/S (удержание)
    if "C1W" in pressed and p1_y > 2:
        p1_y -= 0.1  # плавное движение
    if "C1S" in pressed and p1_y < 38-PADDLE_H:
        p1_y += 0.1
    
    # Игрок 2: UP/DOWN (удержание)
    if "C2W" in pressed and p2_y > 2:
        p2_y -= 0.1
    if "C2S" in pressed and p2_y < 38-PADDLE_H:
        p2_y += 0.1
    
    # Дельта-время для мяча
    current_time = time.time()
    if current_time - last_move >= BALL_SPEED:
        move()
        last_move = current_time
    
    draw()

# Конец игры
if game_over:
    winner = "PLAYER 1" if score1 >= 5 else "PLAYER 2"
    clear(BLACK)
    draw_rect(0, 0, 640, 480, YELLOW)
    cout(f"{winner} WINS!", 30, 19, YELLOW, BLACK)
    cout(f"Score: {score1} - {score2}", 28, 21, WHITE, BLACK)
    cout("Press any button to exit", 25, 23, GREEN, BLACK)
    while True:
        up, buts = update()
        if not up or buts:
            break