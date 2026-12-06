# [최적화 1] 사탕의 중심점을 기준으로 탐색
#
# 1. 가로와 세로 사탕 모두 중심 문자가 'o'라는 공통점이 있다.
# 2. 'o'가 아닌 위치는 탐색 대상에서 제외한다.
# 3. 중심점을 기준으로 좌우와 상하를 각각 확인한다.
# 4. 가로·세로 탐색을 하나의 이중 반복문으로 통합한다.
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
        for j in range(c):
            if arr[i][j] != 'o':
                continue

            # 가로 사탕 확인
            if 0 < j < c - 1:
                if arr[i][j-1] == '>' and arr[i][j+1] == '<':
                    cnt += 1

            # 세로 사탕 확인
            if 0 < i < r - 1:
                if arr[i-1][j] == 'v' and arr[i+1][j] == '^':
                    cnt += 1

    print(cnt)