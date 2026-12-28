# https://projecteuler.net/problem=7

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


ls = []
num = 2

while len(ls) < 10_001:
    if is_prime(num):
        ls.append(num)
    num += 1 if num == 2 else 2   

print(ls[-1]) 