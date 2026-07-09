a = int(input())
b = int(input())

if a % 2 != 0:
    a += 1

even_numbers = []
for i in range(a, b + 1, 2):
    even_numbers.append(str(i))

print(" ".join(even_numbers))
