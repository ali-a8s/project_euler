# https://projecteuler.net/problem=37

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


def is_truncatable(num):
    s = str(num)
    
    if len(s) < 2:
        return False
    
    # right to left 
    for i in range(1, len(s)):
        if not is_prime(int(s[:i])):
            return False
    
    # left to right
    for i in range(1, len(s)):
        if not is_prime(int(s[i:])):
            return False
    
    return True


count = 0
number = 1
total = 0

while count < 11:
    if is_truncatable(number):
        total += number
        count += 1
    number += 1

print(total) 