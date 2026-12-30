import time
import gc
import sys


SHELL = "shell.py"
RUN = True

stack = [SHELL]

BOOT_ERROR = None

if sys.platform == "rp2":
    from machine import Pin, I2C
    try:
        import drivers.audio as audio
        import drivers.ssd1306 as graphics
        from drivers.controllers import *
    except:
        print("Ошибка инициализации драйверов")
        BOOT_ERROR = 1
    try:
        i2c = I2C(0, sda=Pin(4), scl=Pin(5), freq=400000)
        print("I2C устройства:", i2c.scan())
    except Exception as e:
        print(f"Ошибка инициализации I2C устройства {e}")
        BOOT_ERROR = 2
    try:
        display = graphics.SSD1306_I2C(128, 64, i2c)
    except Exception as e:
        print(f"Ошибка инициализации дисплея {e}")
        BOOT_ERROR = 3
else:
    try:
        import drivers.audio_emu as audio
        import drivers.ssd1306emu as graphics
        from drivers.controllers_emu import *
    except:
        print("Ошибка инициализации драйверов")
        BOOT_ERROR = 1
    try:
        display = graphics.SSD1306_I2C(128, 64, None)
    except Exception as e:
        print(f"Ошибка инициализации дисплея {e}")
        BOOT_ERROR = 3

if not BOOT_ERROR is None:
    audio.set_note("D#4")
    for i in range(BOOT_ERROR):
        audio.start_sound()
        time.sleep(0.4)
        audio.stop_sound()
        time.sleep(0.4)
    sys.exit()


def update():
    gc.collect()
    buttons_stack = get_buttons_down()
    if "MENU" in buttons_stack:
        stack.clear()
        return False, buttons_stack
    display.show()
    return True, buttons_stack

def blit_string(text:str, c_tx:int, c_ty:int, invers = False):
    c_tx = c_tx % 16
    c_ty = c_ty % 8
    c_x = c_tx * 8
    c_y = c_ty * 8
    if not invers:
        display.fill_rect(c_x, c_y, len(text)*8, 8, 0)
        display.text(text[0:(16 - c_tx)], c_x, c_y)
    else:
        display.fill_rect(c_x, c_y, len(text)*8, 8, 1)
        display.text(text[0:(16 - c_tx)], c_x, c_y, 0)

def run_program(name:str, args = []):
    global x_cur, y_cur, x_keyboard, y_keyboard

    code = None
    for folder in ("programs", "sysp"):
        try:
            with open(f"{folder}/{name}", "r") as f:
                code = f.read()
            break
        except OSError:
            continue

    if code is None:
        return

    x_cur, y_cur = 0, 0
    x_keyboard, y_keyboard = 0, 0

    try:
        exec(code, {
            "args": args,
            "cout": blit_string,
            "get_buttons_pressed": get_buttons,
            "get_buttons_down": get_buttons_down,
            "update": update,
            "stack": stack,
            "exit": stop_cycle,
            "display": display,
            "exit" : shutdown,
            "get_time" : get_time,
            "audio" : audio,
        })
    except Exception as e:
        print(f"Error {e} in task {name}")
        run_program("messagebox.py", ["You are Invalid", str(e)])

def stop_cycle():
    global RUN
    RUN = False

def shutdown():
    display.fill(0)
    display.show()
    sys.exit()

def get_time():
    if sys.platform == "rp2":
        return time.ticks_ms()
    else:
        return time.time() * 1000

display.fill(0)

while RUN:
    if stack == []:
        stack = [SHELL]
    prog = stack.pop(0)
    run_program(prog)
