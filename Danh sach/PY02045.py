x = input()
while(len(x) > 1):
    x1 = x[0:len(x)//2]
    x2 = x[len(x)//2:]
    x = str(int(x1) + int(x2))
    print(x)
