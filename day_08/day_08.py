with open('input.txt') as f:
    seed, start, length = [line.strip().split(': ')[1] for line in f.readlines()]
start, length = map(int, (start, length))

step = 0
while len(seed)<start+length+1:
    suffix = seed[step:2*step+1][::-1]
    print(f'Step: {step}, suffix: {suffix}')
    seed += suffix
    print(f'New word: {seed}\n')
    step+=1

print(f'sol1: {seed[start-1:start+length-1]}')

