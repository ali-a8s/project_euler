# https://projecteuler.net/problem=39

limit = 1000
counts = [0] * (limit + 1)

for a in range(1, limit):
    for b in range(a, limit):
        c2 = a*a + b*b
        c = int(c2**0.5)
        if c * c == c2:
            p = a + b + c
            if p <= limit:
                counts[p] += 1

answer = counts.index(max(counts))
print(answer, max(counts))