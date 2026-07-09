import math

x = int(input())
div_count = 0

for i in range(1, int(math.isqrt(x)) + 1):
    if x % i == 0:
        div_count += 1
        if i * i != x:
            div_count += 1

print(div_count)
