# https://projecteuler.net/problem=10

def is_prime(n):
    if n < 2:
        return False
    if n < 4:
        return True         
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def solve(num):
    total = 0

    for i in range(1, num):
        if is_prime(i):
            total += i

    return total

print(f"below 10: {solve(10)}")
print(f"below 2 milion: {solve(2_000_000)}")