import sys

hamming = []
def sinh():
    limit = int(pow(10, 18))

    val2 = 1
    while(val2 <= limit):
        val3 = val2
        while(val3 <= limit):
            val5 = val3
            while(val5 <= limit):
                hamming.append(val5)
                val5 *= 5

            val3 *= 3

        val2 *= 2

    hamming.sort()

sinh()
data = sys.stdin.read().split()
n = int(data[0])
# for i in range(len(hamming)):
#     print(hamming[i])
p = 1
out = []
for i in range(n):
    x = int(data[p])
    p+=1
    l = 0
    r = len(hamming) - 1
    ok = -1
    while(l <= r):
        m = (l + r) // 2
        if(hamming[m] == x):
            ok = m
            break
        elif(hamming[m] < x):
            l = m + 1
        else:
            r = m - 1
    if(ok == -1):
        out.append("Not in sequence")
    else:
        out.append(str(ok + 1))
sys.stdout.write("\n".join(out))

