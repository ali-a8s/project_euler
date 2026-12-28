# https://projecteuler.net/problem=53

from math import factorial

def comb_formula(n, r):
    return factorial(n) / (factorial(r) * factorial(n - r))

count = 0

for n in range(1, 101):
    for r in range(1, n + 1):
        if comb_formula(n, r) > 1_000_000:
            count += 1

print(count)