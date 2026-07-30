


CAPS = False
KEYBOARD = 0

while True:
    run, buts = update()
    keys = keyboard(buts, 5,28, CAPS, KEYBOARD)
    if "CAPS" in keys:
        CAPS = not CAPS
    if "ENG" in keys:
        KEYBOARD = 0
    if "RUS" in keys:
        KEYBOARD = 1
    if keys != []:
        if len(keys[0]) == 1:
            print(keys[0])
        if keys[0] == "SPACE":
            print(" ")
        if keys[0] == "ENTER":
            print("\n")
    if not run:
        break