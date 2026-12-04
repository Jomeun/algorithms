# [최적화 2] 탐색 조기 종료
#
# 모든 버섯의 점수는 양수이므로 누적합은 항상 증가한다.
# 따라서 누적합이 100 이상이 된 이후에는
# 100과의 차이가 계속 커지므로 추가 탐색이 불필요하다.
#
# 단, 100 이상이 된 최초의 누적합도 정답 후보이므로
# 반드시 정답 비교를 수행한 후 반복문을 종료한다.
#
# 시간 복잡도: O(N) (최악의 경우)
# 추가 공간 복잡도: O(1) (입력 배열 제외)

arr = [int(input()) for _ in range(10)]

total = 0
answer = 0

for x in arr:
    total += x

    if abs(100 - answer) >= abs(100 - total):
        answer = total

    if total >= 100:
        break

print(answer)