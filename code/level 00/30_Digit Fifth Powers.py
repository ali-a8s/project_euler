# https://projecteuler.net/problem=30

def sum_of_fifth_powers(num):
    """مجموع توان پنجم ارقام یک عدد"""
    return sum(int(d) ** 5 for d in str(num))


def solve():
    upper_limit = 6 * 9 ** 5  
    
    result = 0
    found_numbers = []
    
    for num in range(2, upper_limit + 1):  
        if num == sum_of_fifth_powers(num):
            found_numbers.append(num)
            result += num
    
    return result, found_numbers


answer, numbers = solve()
print(f"numbers: {numbers}")
print(f"total: {answer}")