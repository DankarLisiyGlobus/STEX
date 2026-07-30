print("Hello World!")
clear(reg("BGCOL"))
load_texture_to_buf("coin.bin")
draw_texture(0,0,0)
while True:
    run, buts = update()
    if not run:
        break