with open('input.txt') as f:
    nums = [int(line.strip()) for line in f]

# Counter dictionary
counts = {}
for num in nums:
    counts[num] = counts.get(num, 0) + 1

# Convert to tuples and sort by value (reverse)
countsTuples = [((key), counts[key]) for key in counts.keys()]
countsTuplesSorted = sorted(countsTuples, key= lambda x:x[1], reverse=True)


sol1 = 1
sol2 = 1
for i in range(3):
    sol1 *= countsTuplesSorted[i][0]
    sol2 *= countsTuplesSorted[len(countsTuplesSorted)-1-i][0]
print(f'Solution Part 1: {sol1}')
print(f'Solution Part 2: {sol2}')



