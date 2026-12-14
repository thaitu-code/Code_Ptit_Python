n = int(input())
arr = list(map(int, input().split()))
i = 0
ans = []
for i in range(len(arr)):
    ans.append(arr[i])
    while(len(ans) >= 2):
        # print(f"{ans[-1]} {ans[-2]}")
        if((ans[-1] + ans[-2]) % 2 == 0):
            ans.pop()
            ans.pop()
        else:
            break
print(len(ans))