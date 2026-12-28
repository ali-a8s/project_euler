# https://projecteuler.net/problem=34

from math import factorial

def is_curious(num):
    sum_factorials = sum([factorial(int(i)) for i in str(num)])

    return num == sum_factorials

limit = 7 * factorial(9)
total = 0

for i in range(3, limit):
    if is_curious(i):
        total += i

print(total)