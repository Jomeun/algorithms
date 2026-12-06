# [리팩토링] 기존 가로·세로 완전탐색 방식 유지
#
# 1. 리스트 컴프리헨션으로 입력 코드를 간소화한다.
# 2. 문자열도 인덱스 접근이 가능하므로 리스트 변환을 제거한다.
# 3. 가로 탐색은 문자열 슬라이싱을 활용하여 조건문을 간소화한다.
# 4. range()의 시작값이 0이면 생략한다.
#
# 시간 복잡도: O(R * C)
# 공간 복잡도: O(R * C)

t = int(input())

for _ in range(t):
    input()
    r, c = map(int, input().split())
    arr = [input() for _ in range(r)]

    cnt = 0

    for i in range(r):
        for j in range(c - 2):
            if arr[i][j:j+3] == '>o<':
                cnt += 1

    for j in range(c):
        for i in range(r - 2):
            if arr[i][j] == 'v' and arr[i+1][j] == 'o' and arr[i+2][j] == '^':
                cnt += 1

    print(cnt)