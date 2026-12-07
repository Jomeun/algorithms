# [리팩토링] 방향 벡터를 활용한 중복 코드 제거
#
# 1. 가로, 세로, 대각선 방향을 리스트로 관리한다.
# 2. 행과 열의 변화량을 활용하여 탐색 로직을 통합한다.
# 3. 마지막 칸의 좌표를 확인하여 배열 범위 초과를 방지한다.
# 4. 함수를 활용하여 win 변수와 반복문 탈출 로직을 제거한다.
# 5. 문자열도 인덱싱이 가능하므로 리스트 변환을 제거한다.

arr = [input() for _ in range(10)]

directions = [(0, 1), (1, 0), (1, 1), (1, -1)]


def check_win():
    for i in range(10):
        for j in range(10):
            for di, dj in directions:

                # 탐색할 마지막 칸의 좌표
                ni = i + di * 4
                nj = j + dj * 4

                # 배열 범위를 벗어나는 경우 제외
                if not (0 <= ni < 10 and 0 <= nj < 10):
                    continue

                sub = [
                    arr[i + di*k][j + dj*k]
                    for k in range(5)
                ]

                if sub.count('X') == 4 and sub.count('.') == 1:
                    return True

    return False


print(1 if check_win() else 0)