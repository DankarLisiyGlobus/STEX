import random

CELL = 4
W = 128 // CELL
H = 56 // CELL
STEP_TIME = 200          # мс между шагами змейки

snake = [(10, 7), (9, 7), (8, 7)]
direction = (1, 0)
food = (20, 7)
score = 0
game_over = False


def spawn_food():
    global food
    while True:
        f = (random.randint(0, W - 1), random.randint(0, H - 1))
        if f not in snake:
            food = f
            return


def draw():
    display.fill(0)
    for x, y in snake:
        display.fill_rect(x * CELL, y * CELL, CELL, CELL, 1)
    display.rect(food[0] * CELL + 1, food[1] * CELL + 1, CELL - 2, CELL - 2, 1)
    display.text(str(score), 0, 56, 1)
    display.show()


def step():
    global direction, food, score, game_over
    hx, hy = snake[0]
    dx, dy = direction
    nx, ny = hx + dx, hy + dy

    if nx < 0 or nx >= W or ny < 0 or ny >= H:
        game_over = True
        return
    if (nx, ny) in snake:
        game_over = True
        return

    snake.insert(0, (nx, ny))
    if (nx, ny) == food:
        score += 1
        spawn_food()
    else:
        snake.pop()


spawn_food()
draw()

last_time = get_time()
timer = 0

while not game_over:
    up, buts = update()
    if not up:
        break

    if "MENU" in buts:
        break

    if "W" in buts and direction != (0, 1):
        direction = (0, -1)
    elif "S" in buts and direction != (0, -1):
        direction = (0, 1)
    elif "A" in buts and direction != (1, 0):
        direction = (-1, 0)
    elif "D" in buts and direction != (-1, 0):
        direction = (1, 0)

    # delta_time в миллисекундах
    now = get_time()
    delta_time = now - last_time
    last_time = now

    timer += delta_time
    if timer >= STEP_TIME:
        timer -= STEP_TIME
        step()
        if game_over:
            break
        draw()

# Game Over
display.fill(0)
display.text("GAME OVER", 28, 20, 1)
s = "Score: " + str(score)
display.text(s, (128 - len(s) * 8) // 2, 32, 1)
display.show()

while True:
    up, buts = update()
    if not up:
        break
    if buts:
        break