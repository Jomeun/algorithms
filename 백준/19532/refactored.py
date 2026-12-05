# [리팩토링] 기존 완전탐색 방식 유지
#
# 1. for-else를 활용하여 정답 발견 시 이중 반복문을 탈출한다.
# 2. 정답을 별도 변수에 저장하지 않고 바로 출력한다.
#
# 시간 복잡도: O(N²)
# 공간 복잡도: O(1)

a, b, c, d, e, f = map(int, input().split())

for x in range(-999, 1000):
    for y in range(-999, 1000):
        if a*x + b*y == c and d*x + e*y == f:
            print(x, y)
            break
    else:
        continue
    break