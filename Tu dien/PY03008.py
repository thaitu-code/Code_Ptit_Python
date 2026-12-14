import sys

n = int(input())
dic = {}
for i in range(n - 1):
    u, v = map(int, input().split())
    if(u not in dic):
        dic[u] = 1
    else: dic[u] += 1
    if(v not in dic):
        dic[v] = 1
    else: dic[v] += 1

dic = sorted(dic.items(), key=lambda x: x[1], reverse = True)
if(dic[0][1] != n - 1):
    print("No")
else:
    for i in range(1, len(dic)):
        if(dic[i][1] != 1):
            print("No")
            sys.exit()
    print("Yes")
