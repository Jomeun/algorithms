n = int(input())
arr = []
for _ in range(n):
    x,y = map(int, input().split())
    arr.append([x,y])

"""
면적 구하는거네

가장 높은거 기준으로 양옆에서 오면 되겠구나
높은거 만날때까지 현재 높이 유지하면됨..

"""
arr.sort()

max_idx = 0
for i in range(0,n):
    if(arr[i][1] > arr[max_idx][1]):
        max_idx = i

d = 0

# 왼쪽에서 max 까지
i = 0
while i < max_idx:
    for j in range(i+1, max_idx+1):
        if (arr[i][1] < arr[j][1]):
            d += (arr[j][0] - arr[i][0]) * arr[i][1]
            i = j


# 오른쪽에서 max 까지
i = n-1
while i > max_idx:
    for j in range(i-1, max_idx-1,  -1):
        if (arr[i][1] <= arr[j][1]):
            d += (arr[i][0] - arr[j][0]) * arr[i][1]
            i = j




print(d + arr[max_idx][1])
    
