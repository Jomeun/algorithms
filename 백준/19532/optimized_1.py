# [최적화 1] 탐색 대상 축소
#
# 1. x가 결정되면 방정식을 통해 y를 계산할 수 있다.
# 2. b가 0이면 두 방정식의 순서를 교환한다.
# 3. 계산한 y가 정수이고 범위 내에 존재하는지 확인한다.
# 4. 나머지 방정식을 만족하는지 검증한다.
#
# 시간 복잡도: O(N²) -> O(N)
# 공간 복잡도: O(1)

a, b, c, d, e, f = map(int, input().split())

if b == 0:
    a, b, c, d, e, f = d, e, f, a, b, c

for x in range(-999, 1000):
    if (c - a*x) % b != 0:
        continue

    y = (c - a*x) // b

    if -999 <= y <= 999 and d*x + e*y == f:
        print(x, y)
        break