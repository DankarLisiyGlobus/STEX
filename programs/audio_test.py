# programs/player.py
# Аудио-плеер: 10 мелодий, окно прокрутки 6 строк.
# W/S — выбор, OK — играть, MENU — выход/стоп.

E = 180       # восьмая
Q = 360       # четверть
DQ = 540      # четверть с точкой
H = 720       # половина


# ─── МЕЛОДИИ ────────────────────────────────────────────

ode_to_joy = [
    ("E4", Q), ("E4", Q), ("F4", Q), ("G4", Q),
    ("G4", Q), ("F4", Q), ("E4", Q), ("D4", Q),
    ("C4", Q), ("C4", Q), ("D4", Q), ("E4", Q),
    ("E4", DQ), ("D4", E), ("D4", H),
    ("E4", Q), ("E4", Q), ("F4", Q), ("G4", Q),
    ("G4", Q), ("F4", Q), ("E4", Q), ("D4", Q),
    ("C4", Q), ("C4", Q), ("D4", Q), ("E4", Q),
    ("D4", DQ), ("C4", E), ("C4", H),
]

twinkle = [
    ("C4", Q), ("C4", Q), ("G4", Q), ("G4", Q),
    ("A4", Q), ("A4", Q), ("G4", H),
    ("F4", Q), ("F4", Q), ("E4", Q), ("E4", Q),
    ("D4", Q), ("D4", Q), ("C4", H),
]

happy_birthday = [
    ("G4", E), ("G4", E), ("A4", Q), ("G4", Q), ("C5", Q), ("B4", H),
    ("G4", E), ("G4", E), ("A4", Q), ("G4", Q), ("D5", Q), ("C5", H),
    ("G4", E), ("G4", E), ("G5", Q), ("E5", Q), ("C5", Q), ("D5", Q), ("C5", H),
]

jingle_bells = [
    ("E4", Q), ("E4", Q), ("E4", H),
    ("E4", Q), ("E4", Q), ("E4", H),
    ("E4", Q), ("G4", Q), ("C4", DQ), ("D4", E),
    ("E4", H),
    ("F4", Q), ("F4", Q), ("F4", DQ), ("F4", E),
    ("F4", Q), ("E4", Q), ("E4", Q), ("E4", E), ("E4", E),
    ("E4", Q), ("D4", Q), ("D4", Q), ("E4", Q),
    ("D4", H), ("G4", H),
]

imperial_march = [
    ("G4", Q), ("G4", Q), ("G4", Q),
    ("Eb4", DQ), ("Bb4", E),
    ("G4", Q), ("Eb4", DQ), ("Bb4", E),
    ("G4", H),
    ("D4", Q), ("D4", Q), ("D4", Q),
    ("Eb4", DQ), ("Bb4", E),
    ("G4", Q), ("Eb4", DQ), ("Bb4", E),
    ("G4", H),
]

tetris = [
    ("E5", Q), ("B4", E), ("C5", E), ("D5", Q), ("C5", E), ("B4", E),
    ("A4", Q), ("A4", E), ("C5", E), ("E5", Q), ("D5", E), ("C5", E),
    ("B4", DQ), ("C5", E), ("D5", Q), ("E5", Q),
    ("C5", Q), ("A4", Q), ("A4", H),
    ("D5", DQ), ("F5", E), ("A5", Q), ("G5", E), ("F5", E),
    ("E5", DQ), ("C5", E), ("E5", Q), ("D5", E), ("C5", E),
    ("B4", Q), ("B4", E), ("C5", E), ("D5", Q), ("E5", Q),
    ("C5", Q), ("A4", Q), ("A4", H),
]

fur_elise = [
    ("E5", E), ("D#5", E),
    ("E5", E), ("D#5", E),
    ("E5", E), ("B4", E), ("D5", E), ("C5", E),
    ("A4", Q),
    ("C4", E), ("E4", E), ("A4", E),
    ("B4", Q),
    ("E4", E), ("G#4", E), ("B4", E),
    ("C5", Q),
]

mary_lamb = [
    ("E4", Q), ("D4", Q), ("C4", Q), ("D4", Q),
    ("E4", Q), ("E4", Q), ("E4", H),
    ("D4", Q), ("D4", Q), ("D4", H),
    ("E4", Q), ("G4", Q), ("G4", H),
    ("E4", Q), ("D4", Q), ("C4", Q), ("D4", Q),
    ("E4", Q), ("E4", Q), ("E4", Q), ("E4", Q),
    ("D4", Q), ("D4", Q), ("E4", Q), ("D4", Q), ("C4", H),
]

katyusha = [
    ("A4", Q), ("A4", Q), ("C5", Q), ("B4", Q), ("A4", Q), ("A4", Q),
    ("A4", Q), ("C5", Q), ("B4", Q), ("A4", H),
    ("E5", Q), ("E5", Q), ("G5", Q), ("F5", Q), ("E5", Q), ("E5", Q),
    ("E5", Q), ("G5", Q), ("F5", Q), ("E5", H),
]

prince = [
    ("D4", E), ("Eb4", E // 2), ("F#4", E), ("Eb4", E // 2),
    ("D4", Q), ("C4", E // 2), ("D4", Q),
    ("D4", E), ("Eb4", E // 2), ("F#4", E), ("Eb4", E // 2),
    ("D4", Q), ("C4", E // 2), ("D4", Q),
    ("D4", E), ("Eb4", E // 2), ("F#4", E), ("G4", E),
    ("A4", E), ("Bb4", E // 2), ("A4", Q),
    ("G4", E), ("F#4", E), ("Eb4", E), ("D4", Q),
]

TRACKS = [
    ("Ode to Joy", ode_to_joy),
    ("Twinkle", twinkle),
    ("Happy Birthday", happy_birthday),
    ("Jingle Bells", jingle_bells),
    ("Imperial March", imperial_march),
    ("Tetris", tetris),
    ("Fur Elise", fur_elise),
    ("Mary Lamb", mary_lamb),
    ("Katyusha", katyusha),
    ("Prince Persia", prince),
]

VISIBLE = 6


# ─── ПРОКРУТКА СПИСКА ───────────────────────────────────

def window_start(sel, total, visible):
    start = sel - visible // 2
    if start < 0:
        start = 0
    if start > total - visible:
        start = total - visible
    if start < 0:
        start = 0
    return start

def draw_menu(sel):
    display.fill(0)

    # заголовок + счётчик
    display.text("PLAYER", 0, 0, 1)
    counter = "%d/%d" % (sel + 1, len(TRACKS))
    display.text(counter, 128 - len(counter) * 8, 0, 1)

    start = window_start(sel, len(TRACKS), VISIBLE)
    for row in range(VISIBLE):
        idx = start + row
        if idx >= len(TRACKS):
            break
        y = 9 + row * 9
        name = TRACKS[idx][0][:15]
        if idx == sel:
            display.fill_rect(0, y, 128, 8, 1)
            display.text(name, 1, y, 0)
        else:
            display.text(name, 1, y, 1)

    display.show()


# ─── ПРОИГРЫВАНИЕ ───────────────────────────────────────

def wait(ms):
    t0 = get_time()
    while get_time() - t0 < ms:
        up, buts = update()
        if not up:
            return None
        if "MENU" in buts or "OK" in buts:
            return False
    return True


GAP = 15      # мс между нотами — чтобы одинаковые ноты не сливались

def play_seq(notes):
    for n, d in notes:
        if n is None:
            r = wait(d)
        else:
            audio.set_note(n)
            audio.start_sound()
            r = wait(d)
            audio.stop_sound()
            if r is True:
                r = wait(GAP)
        if r is None:
            return None
        if r is False:
            return False
    return True


# ─── ГЛАВНЫЙ ЦИКЛ ───────────────────────────────────────

selected = 0
draw_menu(selected)

while True:
    up, buts = update()
    if not up:
        break

    if "MENU" in buts:
        break

    if "W" in buts:
        selected = (selected - 1) % len(TRACKS)
        draw_menu(selected)
    elif "S" in buts:
        selected = (selected + 1) % len(TRACKS)
        draw_menu(selected)
    elif "OK" in buts:
        name, notes = TRACKS[selected]
        display.fill(0)
        display.text("PLAYING", 24, 0, 1)
        display.text(name[:15], 0, 20, 1)
        display.text("OK/MENU stop", 0, 44, 1)
        display.show()

        r = play_seq(notes)
        if r is None:
            break
        draw_menu(selected)
