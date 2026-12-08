n = int(input())
arr = []

for _ in range(n):
    x, y = map(int, input().split())
    arr.append([x, y])

arr.sort()

# 가장 높은 기둥의 인덱스
max_idx = 0

for i in range(n):
    if arr[i][1] > arr[max_idx][1]:
        max_idx = i

area = 0

# 왼쪽에서 최고 기둥까지
base = 0

for i in range(1, max_idx + 1):
    if arr[base][1] <= arr[i][1]:
        area += (arr[i][0] - arr[base][0]) * arr[base][1]
        base = i

# 오른쪽에서 최고 기둥까지
base = n - 1

for i in range(n - 2, max_idx - 1, -1):
    if arr[base][1] <= arr[i][1]:
        area += (arr[base][0] - arr[i][0]) * arr[base][1]
        base = i

# 최고 기둥 자체의 면적
area += arr[max_idx][1]

print(area)