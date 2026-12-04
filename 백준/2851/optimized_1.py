# [최적화 1] 누적합 배열 제거
#
# 기존 풀이는 누적합을 리스트에 저장한 후 정답을 탐색했다.
# 하지만 이전 누적합 전체를 참조할 필요가 없으므로
# 현재 누적합(total)과 최적의 값(answer)만 관리한다.
#
# 누적합은 항상 증가하므로 100과의 차이가 같은 경우,
# 나중에 탐색한 값이 더 크다. 따라서 >= 조건으로 처리한다.
#
# 시간 복잡도: O(N)
# 추가 공간 복잡도: O(N) -> O(1) (입력 배열 제외)

arr = [int(input()) for _ in range(10)]

total = 0
answer = 0

for x in arr:
    total += x

    if abs(100 - answer) >= abs(100 - total):
        answer = total

print(answer)