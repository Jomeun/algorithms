# [최적화 1] 근무 인원 수를 활용한 중복 계산 제거
#
# 기존 풀이는 안전요원을 한 명씩 제외할 때마다
# 나머지 안전요원의 근무 시간을 다시 계산했다.
#
# 1. 각 시간대에 근무하는 안전요원의 수를 기록한다.
# 2. 한 명 이상 근무하는 전체 시간을 계산한다.
# 3. 각 안전요원의 단독 근무 시간을 계산한다.
# 4. 단독 근무 시간이 가장 짧은 안전요원을 해고한다.
#
# 중복 근무 시간은 한 명을 해고하더라도 유지되므로
# 전체 근무 시간에서 최소 단독 근무 시간만 빼면 된다.
#
# 시간 복잡도: O(N² × T) -> O(N × T)
# 공간 복잡도: O(N + T)

n = int(input())
cows = [list(map(int, input().split())) for _ in range(n)]

times = [0] * 1000

for s, e in cows:
    for t in range(s, e):
        times[t] += 1

total = sum(t > 0 for t in times)

min_alone = total

for s, e in cows:
    alone = 0

    for t in range(s, e):
        if times[t] == 1:
            alone += 1

    min_alone = min(min_alone, alone)

print(total - min_alone)