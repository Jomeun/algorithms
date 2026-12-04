arr = list(map(int, input().split()))

for x in range(1, 1000000):
    cnt = sum(x % num == 0 for num in arr)

    if cnt >= 3:
        print(x)
        break