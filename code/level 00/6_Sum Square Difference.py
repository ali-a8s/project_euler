# https://projecteuler.net/problem=6

# 1**2 + 2**2 + ... + n**2
def sum_of_the_squares(num):
    return sum([i**2 for i in range(1, num + 1)])

# (1 + 2 ... + n)**2
def square_of_the_sum(num):
    return sum(i for i in range(1, num + 1)) ** 2

result_10 = square_of_the_sum(10) - sum_of_the_squares(10)
result_100 = square_of_the_sum(100) - sum_of_the_squares(100)

print(f"result for 10 is: {result_10}")
print(f"result for 100 is: {result_100}")