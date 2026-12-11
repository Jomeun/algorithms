n = int(input())

arr = []
for _ in range(n):
    x, y = map(int, input().split())
    arr.append([x,y])

# 미리 거리 계산
d_arr = [0]
for i in range(0, n-1):
    sx = arr[i][0]
    sy = arr[i][1]
    ex = arr[i+1][0]
    ey = arr[i+1][1]
    d = abs(ex-sx) + abs(ey-sy)
    d_arr.append(d)

min_d = float("inf")
total = sum(d_arr)

for i in range(1, n-1):
    sx = arr[i-1][0]
    sy = arr[i-1][1]
    ex = arr[i+1][0]
    ey = arr[i+1][1]
    d = abs(ex-sx) + abs(ey-sy)
    d += total - d_arr[i] - d_arr[i+1]
    min_d = min(d, min_d)

"""
x2-x1 + x3-x2
누적합으로 하면?
아니지 그니까 거리를 다 미리 계산하고
0-1-2-3 거리를 다 계산
2가 빠진다면>?
0-1 1-2 2-3 거리 다 계산

해당되는구간은 앞뒤를 빼서 더함


"""

print(min_d)
