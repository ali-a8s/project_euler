# https://projecteuler.net/problem=5

def smallest_multiple(n):
    result = 1

    for i in range(2, n + 1):
        num = i
        d = 2
        while d * d <= num:
            if num % d == 0:
                power = 1
                while num % d == 0:
                    num //= d
                    power *= d
                if result % power != 0:
                    result *= power // gcd_power(result, power)
            d += 1
        if num > 1:
            if result % num != 0:
                result *= num

    return result


def gcd_power(a, b):
    while b:
        a, b = b, a % b
    return a


print(smallest_multiple(10))  # 2520
print(smallest_multiple(20))  # 232792560