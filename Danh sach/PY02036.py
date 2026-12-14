
def gcd(a, b):
    if(b == 0): return a
    return gcd(b, a % b)

n = int(input())
a = map(int, input().split())
a_sorted = sorted(a)
for i in range(0, len(a_sorted)):
    for j in range(i + 1, len(a_sorted)):
        if(gcd(a_sorted[i], a_sorted[j]) == 1):
            print(f"{a_sorted[i]} {a_sorted[j]}")