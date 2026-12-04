with open('input.txt') as f:
    forest = [[c for c in line] for line in f.read().splitlines()]

# We look only row-wise. For each pair a distance d
# we look for the same pair d rows below. This avoids duplicates.
rows, cols =  len(forest), len(forest[0])
'''
sq = 0
for r, row in enumerate(forest):
    for c, char in enumerate(row):
        if char=='#': # found top-left
            for x_dist in range(1, cols-c):
                if row[c+x_dist] == '#': # found top-right
                    # And now we check the bottom two, if we have enough room to the bottom
                    if r + x_dist < rows:
                        if forest[r+x_dist][c]+forest[r+x_dist][c+x_dist]=='##':
                            sq += 1
print(sq)
'''
# A little more readable
sol1 = 0
for r in range(rows):
    for c in range(cols):
        if forest[r][c]!='#': # no tree
            continue
        
        # If tree, we look diagonally, limited either by rows or cols
        for dist in range(1, min(rows-r, cols-c)):
            if forest[r][c+dist] + forest[r+dist][c] + forest[r+dist][c+dist] == '###':
                sol1 += 1
print(f'Solution P1: {sol1}')

'''
Different approach now: lets find all trees first
'''
from itertools import combinations
trees = []
for r in range(rows):
    for c in range(cols):
        if forest[r][c]=='#':
            trees.append((r,c))
print(trees)
print(*combinations(trees, 2))