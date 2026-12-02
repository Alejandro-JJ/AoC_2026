# I think the trick is that we move in "modulo" fasion
# We can at most do 6 steps at a time

pos = {'r':0, 'o':1, 'y':2, 
       'g':3, 'b':4, 'v':5}

def step_len(start_char, end_char):
    dist = pos[end_char] - pos[start_char]
    if dist<1:
        return dist+6
    return dist

def path_len(path):
    sol = 0
    for i in range(0, len(path)-1):
        sol += step_len(path[i], path[i+1]) 
    return sol


with open('input.txt') as f:
    path = [s for s in f.readline().strip()]

# We ALWAYS start at red, damn i missed that detail
path.insert(0, 'r')
print(f'Solution P1: {path_len(path)}')

# For part 2, we can be greedy maybe??
# we wanr to take all r, then all v, then all b...
# This can be done with a custom sort
sorting_weight = ['r', 'v', 'b', 'g', 'y', 'o']
new_path = path.copy()
new_path.sort(key=lambda val:sorting_weight.index(val))
print(f'Solution P2: {path_len(new_path)}')
