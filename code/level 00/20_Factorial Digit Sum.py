# https://projecteuler.net/problem=20

from math import factorial

def sum_of_digits(num):
    return sum(int(d) for d in str(num))

print(sum_of_digits(factorial(100)))