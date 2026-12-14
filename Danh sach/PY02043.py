n = int(input())
for i in range(n):
    s = input()
    tmp = input()
    cnt =0
    j = 0
    while(j < len(s) - len(tmp) + 1):
        x = s[j:j + len(tmp)]
        # print(f"{x} {j}")
        if(x == tmp):
            # print(f"{x} {j}")
            cnt += 1
            j += len(tmp) - 1
        j += 1
    print(cnt)