import sys

def main():
    data = sys.stdin.read().split()

    t = int(data[0])
    p = 1
    out = []
    for i in range(t):
        n = int(data[p])

        arr = list(map(int, data[p + 1: p + n + 1]))
        p += n + 1
        cnt = 0
        arr = sorted(arr)
        for j in range(len(arr) - 2):
            if(arr[j] >= 0):
                break
            l = j + 1
            r = len(arr) - 1

            while(l < r):
                s = arr[j] + arr[l] + arr[r]
                if(s == 0):
                    cnt +=1
                    l+=1
                    r-=1
                    # break
                elif(s < 0):
                    l+=1
                else:
                    r-=1
        out.append(str(cnt))
    print("\n".join(out))

main()
# -3 -1 0 1 2