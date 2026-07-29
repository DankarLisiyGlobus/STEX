print("Hello World!")
clear(reg("BGCOL"))
load_texture_to_buf("t.bin")
draw_texture(0,0,0)
while True:
    run, buts = update()
    buts2 = get_buttons_pressed()
    cout(str(buts2)+"        ", 0,0)
    if not run:
        break