# [최적화 1] 색종이 표시와 넓이 계산을 동시에 처리
#
# 기존 풀이는 색종이를 모두 표시한 후
# 2차원 배열 전체를 다시 탐색하여 넓이를 계산했다.
#
# 1. 아직 색종이가 붙지 않은 영역인지 확인한다.
# 2. 새로운 영역에 색종이를 붙일 때만 넓이를 증가시킨다.
# 3. 도화지 전체를 다시 순회하는 과정을 제거한다.

n = int(input())
arr = [[0] * 100 for _ in range(100)]

answer = 0

for _ in range(n):
    x, y = map(int, input().split())

    for i in range(x, x + 10):
        for j in range(y, y + 10):
            if arr[i][j] == 0:
                arr[i][j] = 1
                answer += 1

print(answer)