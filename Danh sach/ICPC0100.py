# 4 2 4 8 10 5 3 2 1

t = int(input())
for i in range(t):
    n = int(input())
    arr = list(map(int, input().split()))
    cnt =0
    for j in range(0, len(arr) - 1):
        x ,y = min(arr[j], arr[j + 1]), max(arr[j], arr[j + 1])
        while(x * 2 < y):
            x *= 2
            cnt += 1
    print(cnt)
