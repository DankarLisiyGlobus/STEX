# programs/snake.py
import random

# Настройки
WIDTH = 80   # в клетках (640/8)
HEIGHT = 38  # в клетках (480/12 минус место под интерфейс)

# Инициализация
snake = [(40, 20), (40, 21), (40, 22)]  # голова в начале
direction = "UP"
food = None
score = 0
game_over = False

def spawn_food():
    global food
    while True:
        x = random.randint(1, WIDTH-2)
        y = random.randint(3, HEIGHT-1)  # сверху место под счёт
        if (x, y) not in snake:
            food = (x, y)
            break

spawn_food()

def draw():
    clear(BLACK)
    
    # Рамка
    draw_rect(0, 0, 640, 480, GREEN)
    
    # Счёт
    cout(f"SCORE: {score}", 1, 0, GREEN, BLACK)
    cout("MENU - exit", 20, 0, YELLOW, BLACK)
    
    # Еда
    if food:
        fill_rect(food[0]*8, food[1]*12, food[0]*8+8, food[1]*12+12, RED)
    
    # Змейка
    for i, (sx, sy) in enumerate(snake):
        color = YELLOW if i == 0 else GREEN
        fill_rect(sx*8, sy*12, sx*8+8, sy*12+12, color)

def move():
    global snake, direction, food, score, game_over
    
    head_x, head_y = snake[0]
    
    if direction == "UP":
        new_head = (head_x, head_y - 1)
    elif direction == "DOWN":
        new_head = (head_x, head_y + 1)
    elif direction == "LEFT":
        new_head = (head_x - 1, head_y)
    elif direction == "RIGHT":
        new_head = (head_x + 1, head_y)
    
    # Проверка столкновений
    if (new_head[0] <= 0 or new_head[0] >= WIDTH-1 or
        new_head[1] <= 2 or new_head[1] >= HEIGHT-1 or
        new_head in snake):
        game_over = True
        return
    
    snake.insert(0, new_head)
    
    # Съела ли еду?
    if new_head == food:
        score += 10
        spawn_food()
    else:
        snake.pop()

# Главный цикл
draw()
cout("PRESS START TO BEGIN", 25, 19, WHITE, BLACK)

# Ждём нажатия любой кнопки
while True:
    up, buts = update()
    if not up:
        break
    if buts:  # любая кнопка
        break

# Игровой цикл
tick = 0
while not game_over:
    up, buts = update()
    if not up:
        break
    
    # Управление
    if "C1W" in buts and direction != "DOWN":
        direction = "UP"
    elif "C1S" in buts and direction != "UP":
        direction = "DOWN"
    elif "C1A" in buts and direction != "RIGHT":
        direction = "LEFT"
    elif "C1D" in buts and direction != "LEFT":
        direction = "RIGHT"
    
    # Замедление (10 кадров = 1 шаг)
    tick += 1
    if tick >= 18:
        move()
        draw()
        tick = 0

# Конец игры
if game_over:
    cout("GAME OVER!", 32, 19, RED, BLACK)
    cout(f"Final score: {score}", 30, 20, WHITE, BLACK)
    cout("Press any button to exit", 25, 21, YELLOW, BLACK)
    while True:
        up, buts = update()
        if not up or buts:
            break