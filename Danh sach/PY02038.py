
n = int(input())
a = []
cnt = 0
for i in range(n):
    tmp = input()
    a.append(tmp)
for i in range(n):
    for j in range(n):
        if(a[i][j] == 'C'):
            for k1 in range(j + 1, n):
                if(a[i][k1] == 'C'): cnt += 1
            for k2 in range(i + 1, n):
                if(a[k2][j] == 'C'): cnt += 1
print(cnt)
