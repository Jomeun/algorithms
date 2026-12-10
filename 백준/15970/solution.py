n = int(input())
arr = []
for _ in range(n):
    x, y = map(int,input().split())
    arr.append([x,y])

"""
현재 기준으로
왼쪽, 오른쪽 각각 감
각각 발견해서 거리구함
가장 가까운거 저장
"""
d = 0

for i in range(0, n):
    min_d = float('inf')
    for j in range(0, n):
        if(i == j):
            continue
        if(arr[i][1] == arr[j][1]):
            x = abs(arr[j][0] - arr[i][0])
            min_d = min(min_d, x)
    d += min_d





print(d)
