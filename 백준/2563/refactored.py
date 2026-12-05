# [리팩토링] 기존 2차원 배열 방식 유지 및 코드 간소화
#
# 1. 색종이 좌표를 별도 리스트에 저장하지 않는다.
# 2. 좌표를 입력받는 즉시 도화지에 색종이 영역을 표시한다.
# 3. 좌표에 인덱스로 접근하지 않고 x, y 변수를 직접 사용한다.

n = int(input())
arr = [[0] * 100 for _ in range(100)]

for _ in range(n):
    x, y = map(int, input().split())

    for i in range(x, x + 10):
        for j in range(y, y + 10):
            arr[i][j] = 1

print(sum(sum(row) for row in arr))