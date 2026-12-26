# drivers/controllers.py

#gpio 13 12 11 10 9 8

from machine import Pin
import time


menu = Pin(8, Pin.IN, Pin.PULL_UP)
w = Pin(9, Pin.IN, Pin.PULL_UP)
a = Pin(10, Pin.IN, Pin.PULL_UP)
s = Pin(11, Pin.IN, Pin.PULL_UP)
d = Pin(13, Pin.IN, Pin.PULL_UP)
ok = Pin(12, Pin.IN, Pin.PULL_UP)

print("start")
keyboard = {"MENU":menu,
            "W":w,
            "A":a,
            "S":s,
            "D":d,
            "OK":ok,
            }
keyboard_pressed = {"MENU":False,
            "W":False,
            "A":False,
            "S":False,
            "D":False,
            "OK":False,
            }



def check_value(name):
    button = keyboard[name] 
    if button.value() == 0:
        if keyboard_pressed[name] == False:
            keyboard_pressed[name] = True
            return 1
        else:
            return 0
    else:
        keyboard_pressed[name] = False
        return 0
def check_value2(name):
    button = keyboard[name] 
    if button.value() == 0:
        return 1
    else:
        return 0
    
def get_buttons_down():
    result = []
    for key_name in keyboard.keys():
        value = check_value(key_name)
        if value == 1:
            result.append(key_name)
    return result

def get_buttons():
    result = []
    for key_name in keyboard.keys():
        value = check_value2(key_name)
        if value == 1:
            result.append(key_name)
    return result


if __name__ == '__main__':
    while True:
        keys = get_buttons_down()
        if keys != []:
            print(keys)
        time.sleep(0.05)




