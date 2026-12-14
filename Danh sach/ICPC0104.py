t = int(input())
for i in range(t):
    s = input()
    ans = ""
    for char in s:
        if(char.isalpha()):
            ans+=" "
        else:
            ans+=char
    arr = map(int, ans.split())
    print(min(arr))
    # print(ans)