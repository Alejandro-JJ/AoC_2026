from tqdm import tqdm
with open('input.txt') as f:
    data = [line.strip() for line in f.readlines()]

# Create undirected graph - all connections
conns = {}
for line in data:
    a, b = line.split('-')
    a = int(a)
    b = [int(i) for i in b.split(',')]
    # Origin
    if a in conns:
        for i in b:
            conns[a].append(i)
    else:
        conns[a] = b
    # Ends
    for i in b:
        if i in conns:
            conns[i].append(a)
        else:
            conns[i] = [a]

# Corners only have 2 connections
corners = [a for a in conns if len(conns[a])==2]
print(f'Corners: {corners}')

# Center is the node with equal distance to all corners
# I can calculate a map of distances for each corner 
# and find the common element at max dist?

# Also, center has minimum TOTAL distance?

def calculate_distances(x):
    '''
    Will return a dictionary of distances
    to all other points
    '''
    dist = {x:0} # dist 0 to itself
    queue = [x]
    d = 0
    while queue:
        pos = queue.pop(0) # pop left to make a BFS. Crucial in this case
        # Find all points connected to the current one
        nbors = conns[pos]
        d = dist[pos]+1
        for n in nbors:
            if n not in dist:
                dist[n] = d
                queue.append(n)
    return dist

# Center should be the point with equal distance to all corners
dist_to_center= [calculate_distances(c) for c in corners]

for point in tqdm(dist_to_center[0]): # take first as ref
    # and compare to other 3 corners
    d1 = dist_to_center[0][point]
    d2 = dist_to_center[1][point]
    d3 = dist_to_center[2][point]
    d4 = dist_to_center[3][point]
    if all([d==d1 for d in[d2,d3,d4]]):
        print(f'Center is {point}')
        break