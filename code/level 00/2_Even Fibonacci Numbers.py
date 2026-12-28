# https://projecteuler.net/problem=2

def fibonacci(n):
    if n <= 0:
        return None
    if n == 1:
        return 1
    if n == 2:
        return 2
    
    a, b = 1, 2
    for _ in range(3, n + 1):
        a, b = b, a + b
    return b


total = 0
term = 1

while True:
    fib = fibonacci(term)

    if fib > 4_000_000:
        break

    if fib % 2 == 0:
        total += fib

    term += 1

print(total)