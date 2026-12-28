# https://projecteuler.net/problem=3

def prime_factors(num):
    factors = []
    d = 2
    while d * d <= num:
        while num % d == 0:
            factors.append(d)
            num //= d
        d += 1
    if num > 1:
        factors.append(num)
    return factors

print(max(prime_factors(600851475143)))  