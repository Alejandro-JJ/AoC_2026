from itertools import product
from tqdm import tqdm
def read_button(button):
    '''
    Return operation type and value
    '''
    text = button[1:-1] # delete braces
    if text=="bksp":
        return "del", 0
    
    elif text=="oct":
        return "oct", 0

    elif "->" in text:
        a, b = text.split("->")
        return "sub", (int(a),int(b))

    elif "/" in text:
        return "div", int(text[1:])

    elif "*" in text:
        return "mul", int(text[1:])

    else:
        return "wrt", int(text)


# Individual operations
def bksp(display):
    return display//10

def oct_button(display):
    tmp = oct(display)
    return int(tmp[2:])

def sub(display, a, b):
    return int(str(display).replace(str(a), str(b)))

def div(display, val):
    return display//val

def mul(display, val):
    return display*val

def wrt(display, val):
    return display*10 + val

# Parsing
with open('input.txt') as f:
    buttons = [b for b in f.readline().strip().split()]

button_combos = list(product(buttons, repeat=3)) + list(product(buttons, repeat=2)) + list(product(buttons, repeat=1)) 
#button_combos = buttons

print(f"There are {len(button_combos)} button combos")

numbers = set()
for button_combo in tqdm(button_combos):
    #print(f"We try button combo: {button_combo}")
    display = 0
    for button in button_combo:
        op, val = read_button(button)
        #print(f"We have button {op} with value {val}")
        match op:
            case "del":
                display = bksp(display)
            case "oct":
                display = oct_button(display)
            case "sub":
                display = sub(display, val[0], val[1])
            case "div":
                display = div(display, val)
            case "mul":
                display = mul(display, val)
            case "wrt":
                display = wrt(display, val)
    if display not in numbers:
        numbers.add(display)
print(sum(numbers))
        
