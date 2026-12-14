from typing import Dict

s = input()
n = int(input())
Lis = {}
for i in range(0, len(s), 2):
    tmp = int(s[i:i + 2])
    if(len(str(tmp)) >= 2):
        if(tmp not in Lis.keys()):
            Lis[tmp] = 1
        else:
            Lis[tmp] += 1
ok = 0
Lis_sorted = dict(sorted(Lis.items()))
for key, val in Lis_sorted.items():
    if(val >= n):
        print(f"{key} {val}")
        ok = 1
if(ok == 0):
    print("NOT FOUND")