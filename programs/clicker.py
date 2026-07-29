# programs/clicker.py
import random
import time

score = 0
time_left = 10  # секунд
game_over = False
target_x = 40
target_y = 20
start_time = time.time()

def spawn_target():
    global target_x, target_y
    target_x = random.randint(5, 75)
    target_y = random.randint(5, 35)

def draw():
    clear(BLACK)
    draw_rect(0, 0, 640, 480, WHITE)
    cout(f"SCORE: {score}", 1, 0, YELLOW, BLACK)
    cout(f"TIME: {max(0, int(time_left))}", 65, 0, GREEN, BLACK)
    
    if not game_over:
        fill_rect(target_x*8, target_y*12, target_x*8+8, target_y*12+12, RED)

spawn_target()

cout("CLICK THE RED SQUARE!", 25, 18, YELLOW, BLACK)
cout("Press any button", 30, 20, WHITE, BLACK)
time.sleep(1)

while not game_over:
    up, buts = update()
    if not up:
        break
    
    elapsed = time.time() - start_time
    time_left = 10 - elapsed
    
    if time_left <= 0:
        game_over = True
    
    if buts:
        # Проверка, попал ли в цель (любая кнопка = клик)
        # Упрощённо: всегда попадание
        score += 1
        spawn_target()
    
    draw()

clear(BLACK)
cout(f"FINAL SCORE: {score}", 28, 19, YELLOW, BLACK)
if score >= 20:
    cout("EXCELLENT!", 33, 21, GREEN, BLACK)
elif score >= 10:
    cout("GOOD!", 35, 21, GREEN, BLACK)
else:
    cout("KEEP TRYING!", 31, 21, RED, BLACK)
cout("Press any button", 30, 23, WHITE, BLACK)

while True:
    up, buts = update()
    if not up or buts:
        break