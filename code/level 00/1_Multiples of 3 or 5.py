# https://projecteuler.net/problem=1

def solve(below):
    total = 0

    for i in range(1, below):
        if (i % 3 == 0) or (i % 5 == 0):
            total += i

    return total


print(f"for below 10 is: {solve(10)}")
print(f"for below 1000 is: {solve(1000)}")