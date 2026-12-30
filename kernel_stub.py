# kernel_stub.py — заглушка API ядра RPOS
# Позволяет запускать программы из programs/ и sysp/ без ядра:
# ни один вызов ничего не делает, кнопки не нажимаются.
#
# Использование в начале программы:
#     try:
#         update            # имя уже передано ядром?
#     except NameError:
#         from kernel_stub import *


# ─── display (no-op) ───
class _DisplayStub:
    def fill(self, c): pass
    def text(self, s, x, y, c=1): pass
    def pixel(self, x, y, c=1): pass
    def rect(self, x, y, w, h, c=1, f=False): pass
    def fill_rect(self, x, y, w, h, c=1): pass
    def hline(self, x, y, w, c): pass
    def vline(self, x, y, h, c): pass
    def line(self, x1, y1, x2, y2, c): pass
    def blit(self, buf, x, y, key=-1): pass
    def show(self): pass
    def invert(self, v): pass
    def contrast(self, v): pass
    def poweron(self): pass
    def poweroff(self): pass


display = _DisplayStub()


# ─── аргументы, переданные при запуске ───
args = []


# ─── вывод текста (заглушка blit_string) ───
def cout(text, c_tx=0, c_ty=0, invers=False):
    pass


# ─── кнопки ───
def get_buttons_down():
    return []


def get_buttons_pressed():
    return []


def get_time():
    return 100

# в ядре это алиас на get_buttons_down1
get_buttons_down1 = get_buttons_pressed


# ─── главный цикл ───
_running = True


def update():
    # всегда «идём дальше», кнопок нет
    return _running, []


# ─── стек запуска программ ───
stack = []


# ─── выход из текущей программы ───
def exit():
    global _running
    _running = False