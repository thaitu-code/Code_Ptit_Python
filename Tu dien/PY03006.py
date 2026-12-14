n = int(input())
dic = {}
for i in range(n):
    s = input()
    tmp = ""
    for i in range(len(s)):
        if(s[i].isalpha()):
            tmp += s[i]
        else:
            tmp += " "
    tmp = list(tmp.split())
    for char in tmp:
        char = char.lower()
        if(char not in dic):
            dic[char] = 1
        else: dic[char] += 1

dic = sorted(dic.items(), key=lambda x : (-x[1], x[0]))
for i in range(len(dic)):
    print(f"{dic[i][0]} {dic[i][1]}")