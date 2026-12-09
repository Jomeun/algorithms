# [리팩토링] 기존 그리디 방식 유지 및 코드 간소화
#
# 1. 리스트 컴프리헨션을 활용하여 입력을 처리한다.
# 2. 슬라이싱을 활용하여 나머지 후보를 분리한다.
# 3. 리스트가 비어 있는지 직접 검사한다.
# 4. 정렬된 리스트의 마지막 요소(-1)를 활용한다.
# 5. 정렬 후 최댓값을 별도로 계산하지 않는다.
#
# 시간 복잡도: O(N + (K+1) * N * log N) 상한
# 공간 복잡도: O(N)
# N: 후보자 수, K: 매수한 표의 수

n = int(input())
arr = [int(input()) for _ in range(n)]

n1 = arr[0]
others = arr[1:]
cnt = 0

while others:
    others.sort()

    if n1 > others[-1]:
        break

    others[-1] -= 1
    n1 += 1
    cnt += 1

print(cnt)