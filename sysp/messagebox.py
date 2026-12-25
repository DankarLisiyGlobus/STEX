clear(reg("BGCOL"))

if len(args) == 3 and type(args[0]) == str and type(args[1]) == str and type(args[2]) == int:
    title = args[0]
    text = args[1]
    color = args[2]%8
else:
    title = "Invalid args"
    text = "Error: Invalid args"
    color = 1
fill_rect(5*8,17*12,75*8,22*12,WHITE)
draw_rect(5*8+1,17*12+1,75*8-1,22*12-1,color)
cout("*", (80-len(title))//2-2, 18, YELLOW, RED)
cout("*", (80+len(title))//2+1, 18, YELLOW, RED)
cout(title, (80-len(title))//2, 18, BLACK, WHITE)
cout(text, (80-len(text))//2, 20, BLACK, WHITE)

while True:
    run, buts = update()
    if "C1DOWN" in buts:
        break
    if not run:
        break