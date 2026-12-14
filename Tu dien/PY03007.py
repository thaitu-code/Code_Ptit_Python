import sys

data = sys.stdin.read()
data = data.replace("?", ".").replace("!", ".")

lis = data.split(".")

for line in lis:
    tmp = line.split()
    # print(tmp)
    for i in range(len(tmp)):
        cc = ""
        if(i == 0):
            cc = tmp[i][0:1].upper() + tmp[i][1:].lower()
        else:
            cc = tmp[i].lower()
        print(cc, end = " ")
    print()
