# ноты.py — эмулятор для ПК (pygame.mixer)
# API совпадает с версией для Pico (machine.PWM):
#   NOTES, speaker, start_sound, stop_sound, set_freq, set_note

import math
from array import array

try:
    import pygame
    _HAS_PYGAME = True
except ImportError:
    _HAS_PYGAME = False


NOTES = {
    # ─── Октава 2 ───
    "C2": 65.41, "C#2": 69.30, "Db2": 69.30, "D2": 73.42,
    "D#2": 77.78, "Eb2": 77.78, "E2": 82.41, "F2": 87.31,
    "F#2": 92.50, "Gb2": 92.50, "G2": 98.00, "G#2": 103.83,
    "Ab2": 103.83, "A2": 110.00, "A#2": 116.54, "Bb2": 116.54,
    "B2": 123.47,

    # ─── Октава 3 ───
    "C3": 130.81, "C#3": 138.59, "Db3": 138.59, "D3": 146.83,
    "D#3": 155.56, "Eb3": 155.56, "E3": 164.81, "F3": 174.61,
    "F#3": 185.00, "Gb3": 185.00, "G3": 196.00, "G#3": 207.65,
    "Ab3": 207.65, "A3": 220.00, "A#3": 233.08, "Bb3": 233.08,
    "B3": 246.94,

    # ─── Октава 4 ───
    "C4": 261.63, "C#4": 277.18, "Db4": 277.18, "D4": 293.66,
    "D#4": 311.13, "Eb4": 311.13, "E4": 329.63, "F4": 349.23,
    "F#4": 369.99, "Gb4": 369.99, "G4": 392.00, "G#4": 415.30,
    "Ab4": 415.30, "A4": 440.00, "A#4": 466.16, "Bb4": 466.16,
    "B4": 493.88,

    # ─── Октава 5 ───
    "C5": 523.25, "C#5": 554.37, "Db5": 554.37, "D5": 587.33,
    "D#5": 622.25, "Eb5": 622.25, "E5": 659.25, "F5": 698.46,
    "F#5": 739.99, "Gb5": 739.99, "G5": 783.99, "G#5": 830.61,
    "Ab5": 830.61, "A5": 880.00, "A#5": 932.33, "Bb5": 932.33,
    "B5": 987.77,

    # ─── Октава 6 ───
    "C6": 1046.50, "C#6": 1108.73, "Db6": 1108.73, "D6": 1174.66,
    "D#6": 1244.51, "Eb6": 1244.51, "E6": 1318.51, "F6": 1396.91,
    "F#6": 1479.98, "Gb6": 1479.98, "G6": 1567.98, "G#6": 1661.22,
    "Ab6": 1661.22, "A6": 1760.00, "A#6": 1864.66, "Bb6": 1864.66,
    "B6": 1975.53,

    # ─── C7 ───
    "C7": 2093.00,
}


_SAMPLE_RATE = 22050      # Гц
_TONE_MS = 50             # длина куска, который зацикливаем


def _ensure_mixer():
    """Инициализирует mixer под моно 22050 Гц. Возвращает True, если готов."""
    if not _HAS_PYGAME:
        return False
    try:
        info = pygame.mixer.get_init()
        if info is None:
            pygame.mixer.init(
                frequency=_SAMPLE_RATE, size=-16, channels=1, buffer=512)
        else:
            rate, fmt, ch = info
            if rate != _SAMPLE_RATE or ch != 1:
                pygame.mixer.quit()
                pygame.mixer.init(
                    frequency=_SAMPLE_RATE, size=-16, channels=1, buffer=512)
        return True
    except Exception as e:
        print("[ноты] mixer init failed:", e)
        return False


def _make_tone(freq):
    """Генерирует квадратную волну и возвращает pygame.mixer.Sound."""
    n = int(_SAMPLE_RATE * _TONE_MS / 1000)
    samples = array('h')
    for i in range(n):
        t = i / _SAMPLE_RATE
        v = 16000 if math.sin(2 * math.pi * freq * t) >= 0 else -16000
        samples.append(v)
    return pygame.mixer.Sound(buffer=samples.tobytes())


class _PWM:
    """Замена machine.PWM: freq() и duty_u16()."""
    def __init__(self, pin=None, freq=500, duty_u16=0):
        self._pin = pin
        self._freq = freq
        self._duty = duty_u16
        self._sound = None
        self._channel = None

    def freq(self, value=None):
        if value is None:
            return self._freq
        self._freq = int(value)
        if self._duty > 0:
            self._restart()

    def duty_u16(self, value=None):
        if value is None:
            return self._duty
        self._duty = int(value)
        if self._duty == 0:
            self._stop()
        else:
            self._restart()

    def deinit(self):
        self._stop()
        self._duty = 0

    def _stop(self):
        if self._channel is not None:
            try:
                self._channel.stop()
            except Exception:
                pass
            self._channel = None

    def _restart(self):
        self._stop()
        if self._freq <= 0:
            return
        if not _ensure_mixer():
            return
        try:
            self._sound = _make_tone(self._freq)
            self._channel = self._sound.play(-1)
        except Exception as e:
            print("[ноты] play failed:", e)


class Pin:
    """Заглушка machine.Pin — принимает что угодно, ничего не делает."""
    def __init__(self, *args, **kwargs):
        pass


# ===== Публичный API (1 в 1 как на Pico) =====

speaker = _PWM(Pin(0))


def start_sound():
    speaker.duty_u16(32767)


def stop_sound():
    speaker.duty_u16(0)


def set_freq(freq):
    speaker.freq(int(freq))


def set_note(note):
    set_freq(NOTES.get(note, 0))


# В оригинале в конце файла было:
#     speaker.duty_u16(32767)
# Оно стартует 500 Гц тон сразу при импорте. В эмуляторе
# оставил закомментированным, чтобы не пищало при `import ноты`.
# Раскомментируй, если нужно точное совпадение поведения.
# speaker.duty_u16(32767)