# [최적화 1] 동일한 상태를 가진 화분을 그룹으로 관리
#
# 1. 연속된 A개의 화분은 항상 함께 물을 받는다.
# 2. 같은 그룹에 속한 화분의 수분량은 항상 동일하다.
# 3. A가 N의 약수이므로 N // A개의 그룹으로 나눌 수 있다.
# 4. 각 화분의 수분량 대신 그룹의 수분량만 관리한다.
#
# 시간 복잡도: O(D * N) -> O(D * (N // A))
# 공간 복잡도: O(N) -> O(N // A)

n, k, a, b = map(int, input().split())

size = n // a
arr = [k] * size

s = 0
day = 0

while 0 not in arr:
    arr[s] += b

    for i in range(size):
        arr[i] -= 1

    day += 1
    s = (s + 1) % size

print(day)