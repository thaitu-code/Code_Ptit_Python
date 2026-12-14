import math
import sys


def check(x):
    if(x < 2): return False
    for i in range(2, int(math.sqrt(x)) + 1):
        if(x % i == 0):
            return False
    return True
n = int(input())
a = list(map(int, input().split()))
b = []
sum = 0
sum_b = 0
for x in a:
    if(x not in b):
        b.append(x)
        sum_b += x
for i in range(len(b)):
    sum += b[i]
    if(check(sum) and check(sum_b - sum)):
        print(i)
        sys.exit()
print("NOT FOUND")

