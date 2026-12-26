display.fill(0)

if len(args) == 2 and type(args[0]) == str and type(args[1]) == str:
    title = args[0]
    text = args[1]
else:
    title = "Error"
    text = "Invalid args"
cout(title, 0, 0)

def chunks(s, n):
    for i in range(0, len(s), n):
        yield s[i:i+n]

for row, part in enumerate(chunks(text, 15)):
    cout(part, 0, row + 1)


while True:
    run, buts = update()
    if "OK" in buts:
        break
    if not run:
        break