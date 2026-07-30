

params = {"COL":["col", reg("COL")], 
          "COL2":["col", reg("COL2")], 
          "BGCOL":["col", reg("BGCOL")], 
          "BGCOL2":["col", reg("BGCOL2")],
          #"USERNAME":[str, reg("USERNAME")],
          }
params_list = list(params.keys())

but_i = 1
max_but_i = len(params.keys())

def draw_menu():
    clear(reg("BGCOL"))
    cout(f"Hello {reg("USERNAME")}.  To save press C1DOWN", 0, 0)
    for i, name in enumerate(params.keys()):
        if i != but_i:
            cout(name, 3, 2+i*2)
            if params[name][0] == "col":
                cout("+", 20, 2+i*2, col = params[name][1], bgcol = params[name][1])

        else:
            cout(name, 3, 2+i*2, col = reg("COL2"), bgcol = reg("BGCOL2"))
            if params[name][0] == "col":
                cout("+", 20, 2+i*2, col = params[name][1], bgcol = params[name][1])


def change(buttons:list):
    param_name = params_list[but_i]
    type_param = params[param_name][0]
    value_param = params[param_name][1]
    if type_param == "col":
        if "C1A" in buts:
            if value_param >= 1:
                value_param -= 1
            else:
                value_param = 7
            params[param_name][1] = value_param
        elif "C1D" in buts:
            value_param += 1
            value_param = value_param%8
            params[param_name][1] = value_param
        

draw_menu()

while True:
    run, buts = update()
    if "C1W" in buts:
        if but_i >= 1:
            but_i -= 1
        else:
            but_i = max_but_i-1
    elif "C1S" in buts:
        but_i += 1
        but_i = but_i%max_but_i
    elif "C1DOWN" in buts:
        for param_name in params_list:
            type_value = ""
            type_param = params[param_name][0]
            if type_param in ["int", "col"]:
                type_value = "int"
            elif type_param in ["str"]:
                type_value = "str"
            else:
                continue
            write_reg(param_name, type_value, params[param_name][1])
    draw_menu()
    change(buts)
    if not run:
        break