import pygame

buttons = {
    pygame.K_w:"C1W",
    pygame.K_a:"C1A",
    pygame.K_s:"C1S",
    pygame.K_d:"C1D",

    pygame.K_TAB:"C1MENU",
    pygame.K_CAPSLOCK:"C1UP",
    pygame.K_LSHIFT:"C1DOWN",

    pygame.K_UP:"C2W",
    pygame.K_LEFT:"C2A",
    pygame.K_DOWN:"C2S",
    pygame.K_RIGHT:"C2D",

    pygame.K_NUMLOCK:"C2MENU",
    pygame.K_RETURN:"C2UP",
    pygame.K_RSHIFT:"C2DOWN",
}

def get_buttons():
    buttons_l = []
    keys = pygame.key.get_pressed()
    for but in buttons:
        if keys[but]:
            buttons_l.append(buttons[but])
    return buttons_l

# Запоминаем прошлый кадр
_prev_keys = set()

def get_buttons_down():
    global _prev_keys
    buttons_l = []
    
    # Получаем текущие нажатые клавиши
    keys = pygame.key.get_pressed()
    curr_keys = set()
    for but in buttons:
        if keys[but]:
            curr_keys.add(but)
    
    # Находим новые нажатия (текущие минус предыдущие)
    new_keys = curr_keys - _prev_keys
    
    # Формируем результат
    for key in new_keys:
        buttons_l.append(buttons[key])
    
    # Сохраняем для следующего вызова
    _prev_keys = curr_keys
    
    return buttons_l