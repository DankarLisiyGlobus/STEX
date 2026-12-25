from pynput import keyboard
import threading

buttons = {
    'w': "C1W",
    'a': "C1A",
    's': "C1S",
    'd': "C1D",

    keyboard.Key.tab:       "C1MENU",
    keyboard.Key.caps_lock: "C1UP",
    keyboard.Key.shift_l:   "C1DOWN",
}

_pressed = set()
_prev = set()
_lock = threading.Lock()


def _to_btn(key):
    if isinstance(key, keyboard.KeyCode):
        return buttons.get(key.char.lower()) if key.char else None
    return buttons.get(key)


def _on_press(key):
    btn = _to_btn(key)
    if btn:
        with _lock:
            _pressed.add(btn)


def _on_release(key):
    btn = _to_btn(key)
    if btn:
        with _lock:
            _pressed.discard(btn)


_listener = keyboard.Listener(on_press=_on_press, on_release=_on_release)
_listener.start()
_listener.wait()   # ждём готовности, чтобы не потерять первые нажатия


def get_buttons_down1():
    with _lock:
        return list(_pressed)


def get_buttons_down():
    global _prev
    with _lock:
        new = _pressed - _prev
        _prev = set(_pressed)
    return list(new)