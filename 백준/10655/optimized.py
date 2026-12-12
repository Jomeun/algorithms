# [최적화 1] 최대 단축 거리 계산
#
# 1. 전체 이동 거리를 계산한다.
# 2. 체크포인트를 건너뛸 때 줄어드는 거리를 계산한다.
# 3. 전체 거리에서 최대 단축 거리를 뺀다.
# 4. 구간별 거리를 저장하는 리스트를 제거한다.
#
# 시간 복잡도: O(N)
# 추가 공간 복잡도: O(1) (입력 배열 제외)

def distance(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


n = int(input())
arr = [list(map(int, input().split())) for _ in range(n)]

total = sum(
    distance(arr[i], arr[i+1])
    for i in range(n-1)
)

max_save = 0

for i in range(1, n-1):
    before = distance(arr[i-1], arr[i])
    after = distance(arr[i], arr[i+1])
    direct = distance(arr[i-1], arr[i+1])

    save = before + after - direct
    max_save = max(max_save, save)

print(total - max_save)