# https://projecteuler.net/problem=33

from fractions import Fraction

result = Fraction(1, 1)

for num in range(10, 100):
    for den in range(num + 1, 100):
        s_num = str(num)
        s_den = str(den)

        for i in range(2):
            for j in range(2):
                if s_num[i] == s_den[j] and s_num[i] != '0':
                    new_num = int(s_num[1 - i])
                    new_den = int(s_den[1 - j])

                    if new_den != 0 and num * new_den == den * new_num:
                        result *= Fraction(num, den)

print(result.denominator)