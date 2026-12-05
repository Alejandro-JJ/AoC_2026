from itertools import product
from tqdm import tqdm

def press_button(curr_display, button):
    """
    A refactored function function to parse the button
    AND apply the operation, all at once
    Might make part 2 easier
    The button should be stripped from [ ]
    """
    if button=="bksp":
        return curr_display//10
    
    elif button=="oct":
        return int(oct(curr_display)[2:])

    elif "->" in button:
        old_dig, new_dig = button.split("->")
        return int(str(curr_display).replace(old_dig, new_dig))
    
    elif "/" in button:
        return curr_display//int(button[1:])

    elif "*" in button:
        return curr_display*int(button[1:])
    
    elif button==" ": # I need this for no-action 
        return curr_display
    
    else: # add digit
        return curr_display*10+int(button)


# Parsing
with open('input.txt') as f:
    # we get rid of parentheses here
    buttons = [b[1:-1] for b in f.readline().strip().split()]

# Add a no-action button to have all possible combos
buttons_ext = buttons.copy()
buttons_ext.append(" ")

sol_1 = set()
button_combos = list(product(buttons_ext, repeat=3))
for button_combo in button_combos:
    display = 0
    for button in button_combo:
        display = press_button(display, button)
    if display not in sol_1:
        sol_1.add(display)
print(f'Solution P1: {sum(sol_1)}')



# BFS for part 2
reach = set()
queue = [0]

while queue:
    #if len(queue)%10==0:
    #    print(len(queue))

    curr = queue.pop()

    for button in buttons:
        number = press_button(curr, button)
        if number not in reach and number<=9999:
            reach.add(number)
            queue.append(number)
print(f'Solution P2: {sum(reach)}')
