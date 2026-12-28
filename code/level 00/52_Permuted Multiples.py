# https://projecteuler.net/problem=52

def is_permuted_multiples(num):
    s = sorted(str(num))
    for i in range(2, 7):
        if sorted(str(num * i)) != s:
            return False
    return True

num = 1
while True:
    if is_permuted_multiples(num):
        break
    num += 1

print(num)