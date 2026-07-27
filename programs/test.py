print("Hello World!")
clear(MAGENTA)
load_texture_to_buf("t.bin")
draw_texture(0,0,0)
while True:
    run, buts = update()
    if not run:
        break