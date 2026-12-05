n = int(input())
arr = [int(input()) for _ in range(n)]

for s in arr:
    cnt = 0
    for d in range(2, 1000001):
        if s%d == 0:
            print("NO")
            break
    else:
        print("YES")
