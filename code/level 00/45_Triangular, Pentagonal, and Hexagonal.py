# https://projecteuler.net/problem=45

def is_pentagonal(x):
    disc = 1 + 24 * x
    s = int(disc ** 0.5)
    return s * s == disc and (1 + s) % 6 == 0

def is_hexagonal(x):
    disc = 1 + 8 * x
    s = int(disc ** 0.5)
    return s * s == disc and (1 + s) % 4 == 0

n = 286
while True:
    t = n * (n + 1) // 2
    if is_pentagonal(t) and is_hexagonal(t):
        print(t)
        break
    n += 1