# https://projecteuler.net/problem=36

def is_palindrome (num):
    return str(num) == str(num)[::-1]

total = 0

for num in range(1, 1_000_000):
    if is_palindrome(num):
        base_2 = int(bin(num)[2:])
        if is_palindrome(base_2):
            total += num
            print(f"{num} = {base_2}")

print(total)