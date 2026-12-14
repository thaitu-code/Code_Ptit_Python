
arr = []
n = int(input())
for i in range(n):
    s = input()
    tmp = ""
    for char in s:
        if(char.isalpha()):
            tmp+=" "
        else: tmp += char
    tmp = tmp.split()
    for char in tmp:
        arr.append(int(char))
arr.sort()
for char in arr:
    print(char)