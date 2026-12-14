
s = input()
Lis = {}
for i in range(0, len(s), 2):
    tmp = int(s[i:i + 2])
    if(len(str(tmp)) >= 2):
        if(tmp not in Lis.keys()):
            Lis[tmp] = 1
        else:
            Lis[tmp] += 1
for key, val in Lis.items():
    print(f"{key} {val}")