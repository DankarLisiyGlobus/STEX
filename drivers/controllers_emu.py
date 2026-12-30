from pynput import keyboard
import threading

buttons = {
    'w': "W",
    'a': "A",
    's': "S",
    'd': "D",

    keyboard.Key.tab:       "MENU",
    keyboard.Key.shift_l:   "OK",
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


def get_buttons():
    with _lock:
        return list(_pressed)


def get_buttons_down():
    global _prev
    with _lock:
        new = _pressed - _prev
        _prev = set(_pressed)
    return list(new)
