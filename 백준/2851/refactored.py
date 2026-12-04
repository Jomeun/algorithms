# [리팩토링] 기존 누적합 방식 유지 및 코드 간소화
#
# 1. 절대값을 직접 계산하는 조건문을 abs()로 대체한다.
# 2. 누적합은 항상 증가하므로 100과의 차이가 같은 경우,
#    나중에 탐색한 값이 더 크다. 따라서 >= 조건으로 처리한다.
# 3. answer를 통해 현재 최적의 차이를 계산할 수 있으므로
#    차이를 별도로 관리하던 d1, d2 변수를 제거한다.
#
# 알고리즘 자체는 변경하지 않고 가독성을 개선한다.
#
# 시간 복잡도: O(N)
# 추가 공간 복잡도: O(N) (입력 배열 제외)

arr = [int(input()) for _ in range(10)]

arr_sum = [0]

for i in range(10):
    arr_sum.append(arr_sum[i] + arr[i])

answer = 0

for x in arr_sum:
    if abs(100 - answer) >= abs(100 - x):
        answer = x

print(answer)