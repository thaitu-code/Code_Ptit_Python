t = int(input())
for i in range(t):
    x, y = map(int, input().split())
    s1 = input().strip()
    if len(s1.split()) > 1:
        s1, s2 = s1.split()
    else:
        s2 = input().strip()
    min_x = str(min(x, y))
    max_x = str(max(x, y))
    print(f"{int(s1.replace(max_x, min_x)) + int(s2.replace(max_x, min_x))} {int(s1.replace(min_x, max_x)) + int(s2.replace(min_x, max_x))}")
