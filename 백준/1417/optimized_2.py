# [최적화 2] 힙을 활용한 최댓값 관리
#
# 1. 후보들의 득표수를 힙으로 관리한다.
# 2. 최소 힙에 음수를 저장하여 최대 힙처럼 활용한다.
# 3. 가장 많은 표를 가진 후보를 꺼낸다.
# 4. 해당 후보의 표를 하나 감소시킨 후 다시 삽입한다.
# 5. 매번 전체 후보를 탐색하거나 정렬하지 않는다.
#
# 힙 초기화: O(N)
# 시간 복잡도: O(N + K * log N)
# 공간 복잡도: O(N)

from heapq import heapify, heappop, heappush

n = int(input())
arr = [int(input()) for _ in range(n)]

n1 = arr[0]
others = [-x for x in arr[1:]]
heapify(others)

cnt = 0

while others and n1 <= -others[0]:
    vote = -heappop(others)
    vote -= 1

    heappush(others, -vote)

    n1 += 1
    cnt += 1

print(cnt)