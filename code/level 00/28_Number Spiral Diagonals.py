# https://projecteuler.net/problem=28

size = 1001
total = 1
current = 1
step = 2

while step < size:
    for _ in range(4):
        current += step
        total += current
    step += 2

print(total)