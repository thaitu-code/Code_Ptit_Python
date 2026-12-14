
s = input()
lis = []
for i in range(0, len(s), 2):
    tmp = int(s[i:i + 2])
    if(len(str(tmp)) >= 2 and tmp not in lis):
        lis.append(tmp)
for x in lis:
    print(x, end=" ")