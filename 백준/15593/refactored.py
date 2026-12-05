# [리팩토링] 기존 완전탐색 방식 유지 및 코드 간소화
#
# 1. 리스트 컴프리헨션을 활용하여 입력 코드를 간소화한다.
# 2. answer를 반복문 외부에서 관리한다.
# 3. times[t]는 이미 1이어도 다시 1을 할당해도 되므로
#    불필요한 조건문을 제거한다.
# 4. 근무 종료 시점은 포함하지 않으므로 길이 1000이면 충분하다.
#
# 시간 복잡도: O(N² × T)
# 공간 복잡도: O(N + T)
# N: 안전요원 수, T: 전체 시간 범위

n = int(input())
cows = [list(map(int, input().split())) for _ in range(n)]

answer = 0

for i in range(n):
    times = [0] * 1000

    for j in range(n):
        if i == j:
            continue

        for t in range(cows[j][0], cows[j][1]):
            times[t] = 1

    answer = max(answer, sum(times))

print(answer)