# [최적화 1] 좌표 간 거리 사전 계산
#
# 1. 두 좌표 사이의 거리는 방문 순서와 관계없이 동일하다.
# 2. 모든 좌표 쌍의 거리를 미리 계산하여 2차원 배열에 저장한다.
# 3. A에서 B까지의 거리와 B에서 A까지의 거리는 동일하므로
#    한 번만 계산하여 양쪽에 저장한다.
# 4. 순열 탐색 시 거리를 직접 계산하지 않고 저장된 값을 사용한다.
#
# 거리 계산 횟수: 18회 -> 6회

from itertools import permutations
from math import dist

arr = [list(map(int, input().split())) for _ in range(4)]

distances = [[0] * 4 for _ in range(4)]

for i in range(4):
    for j in range(i + 1, 4):
        distances[i][j] = dist(arr[i], arr[j])
        distances[j][i] = distances[i][j]

answer = float('inf')

for humans in permutations(range(1, 4)):
    total = 0
    prev = 0

    for h in humans:
        total += distances[prev][h]
        prev = h

    answer = min(answer, total)

print(int(answer))