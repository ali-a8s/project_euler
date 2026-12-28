# https://projecteuler.net/problem=16

def sum_of_digits(num):
    return sum(int(d) for d in str(num))

print(sum_of_digits(2**1000))  # 1366