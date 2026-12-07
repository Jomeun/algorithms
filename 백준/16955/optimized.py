# [최적화 1] 빈칸을 중심으로 탐색
#
# 1. 돌을 놓을 수 있는 빈칸만 탐색 대상으로 선택한다.
# 2. 각 방향에서 연속된 X의 개수를 계산한다.
# 3. 정방향과 역방향의 X 개수 합이 4 이상이면 승리한다.
# 4. 별도의 부분 리스트를 생성하지 않는다.
#
# 한 방향에서 최대 4칸까지만 확인하면 충분하다.

arr = [input() for _ in range(10)]

directions = [(0, 1), (1, 0), (1, 1), (1, -1)]


def count_stones(i, j, di, dj):
    cnt = 0

    for k in range(1, 5):
        ni = i + di * k
        nj = j + dj * k

        if not (0 <= ni < 10 and 0 <= nj < 10):
            break

        if arr[ni][nj] != 'X':
            break

        cnt += 1

    return cnt


def check_win():
    for i in range(10):
        for j in range(10):
            if arr[i][j] != '.':
                continue

            for di, dj in directions:
                forward = count_stones(i, j, di, dj)
                backward = count_stones(i, j, -di, -dj)

                if forward + backward >= 4:
                    return True

    return False


print(1 if check_win() else 0)