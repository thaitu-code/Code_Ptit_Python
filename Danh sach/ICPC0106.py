DIGITS = "0123456789ABCDEF"

def changedigit(x):
    i = 0
    ans = 0
    for j in range(len(x) - 1, -1, -1):
        ans += int(x[j]) * int(pow(2, i))
        i+=1
    return DIGITS[ans]

t = int(input())
for i in range(t):
    b = int(input())
    s = input()
    if(b == 2):
        print(s)
        continue
    else:
        j = 0
        ans = []
        if(b == 4):
            j =2
        elif(b == 8):
            j = 3
        else: j = 4
        for k in range(len(s), 0, -j):
            tmp = s[max(0, k - j):k]
            x = changedigit(tmp)
            ans.append(str(x))
        ans.reverse()
        print("".join(ans))
