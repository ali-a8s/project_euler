# https://projecteuler.net/problem=42

letters_dict = {
    'A': 1, 'B': 2, 'C': 3, 'D': 4, 'E': 5, 'F': 6,
    'G': 7, 'H': 8, 'I': 9, 'J': 10, 'K': 11, 'L': 12,
    'M': 13, 'N': 14, 'O': 15, 'P': 16, 'Q': 17, 'R': 18,
    'S': 19, 'T': 20, 'U': 21, 'V': 22, 'W': 23, 'X': 24,
    'Y': 25, 'Z': 26
}

def count_value(name):
    return sum(letters_dict[i] for i in name)

def is_triangle(num):
    if num < 0:
        return False

    discriminant = 1 + 8 * num
    sqrt_disc = int(discriminant ** 0.5)
    
    if sqrt_disc * sqrt_disc != discriminant:
        return False
    
    n = (-1 + sqrt_disc) // 2
    return n * (n + 1) // 2 == num

path = r"C:\Users\LOQ\Code\project_euler\data\0042_words.txt"

with open(path, 'r', encoding="utf-8") as f:
    context = f.read()

words = [word.strip().strip('"') for word in context.split(',')]

count = 0

for word in words:
    value = count_value(word)
    if is_triangle(value):
        count += 1

print(count)