# [리팩토링] 기존 시뮬레이션 방식 유지 및 코드 간소화
#
# 1. 물을 줄 화분의 인덱스를 저장하는 리스트를 제거한다.
# 2. 물을 주는 과정과 수분이 감소하는 과정을 분리한다.
# 3. 나머지 연산자(%)를 활용하여 시작점을 순환시킨다.
#
# 시간 복잡도: O(D * N * A) -> O(D * N)
# 공간 복잡도: O(N)
# D: 첫 화분이 죽기까지 걸리는 일수

n, k, a, b = map(int, input().split())

arr = [k] * n
s = 0
day = 0

while 0 not in arr:
    for i in range(s, s + a):
        arr[i] += b

    for i in range(n):
        arr[i] -= 1

    day += 1
    s = (s + a) % n

print(day)