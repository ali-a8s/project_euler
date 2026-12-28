# https://projecteuler.net/problem=48

def self_powers(num):
    ls = [i**i for i in range(1, num + 1)]
    return sum(ls)


print(f"for 1-10: {self_powers(10)}")

last10 = self_powers(1000) % 10**10
print(f"last 10 digits for 1-1000: {last10}")