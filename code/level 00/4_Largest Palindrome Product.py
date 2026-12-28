# https://projecteuler.net/problem=4

def is_palindrome (num):
    return str(num) == str(num)[::-1]


c_max = 0

for a in range(100, 1000):
    for b in range(100, 1000):
        c = a * b
        if is_palindrome(c) and c > c_max:
            c_max = c

print(c_max)            