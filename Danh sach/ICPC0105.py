t = int(input())
for i in range(t):
    s = input()
    arr = ""
    for char in s:
        if(char.isalpha()):
            arr += " "
        else: arr += char
    ans = map(int, arr.split())
    print(max(ans))