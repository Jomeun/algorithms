# [리팩토링] 기존 완전탐색 방식 유지 및 코드 간소화
#
# 1. 리스트 컴프리헨션을 활용하여 좌표를 입력받는다.
# 2. permutations()를 활용하여 방문 순서를 자동으로 생성한다.
# 3. math.dist()를 활용하여 거리 계산 공식을 간소화한다.
# 4. 방문 순서에 따른 거리 계산을 반복문으로 처리한다.
# 5. 정렬하지 않고 최솟값만 관리한다.
# 6. int()를 활용하여 최종 거리의 소수점 이하를 버린다.

from itertools import permutations
from math import dist

arr = [list(map(int, input().split())) for _ in range(4)]

answer = float('inf')

for humans in permutations(range(1, 4)):
    total = 0
    prev = 0

    for h in humans:
        total += dist(arr[prev], arr[h])
        prev = h

    answer = min(answer, total)

print(int(answer))