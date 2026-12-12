# [리팩토링] 거리 계산 로직 공통화
#
# 1. 맨해튼 거리 계산을 함수로 분리한다.
# 2. 리스트 컴프리헨션으로 입력을 처리한다.
# 3. 구간별 거리를 사전에 계산하여 재사용한다.
#
# 시간 복잡도: O(N)
# 공간 복잡도: O(N)

def distance(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


n = int(input())
arr = [list(map(int, input().split())) for _ in range(n)]

d_arr = [0] + [
    distance(arr[i], arr[i+1])
    for i in range(n-1)
]

total = sum(d_arr)
min_d = float("inf")

for i in range(1, n-1):
    d = total - d_arr[i] - d_arr[i+1]
    d += distance(arr[i-1], arr[i+1])

    min_d = min(min_d, d)

print(min_d)