# [최적화 1] 불필요한 정렬 제거
#
# 1. 전체 후보의 정렬이 아니라 최댓값만 필요하다.
# 2. max()로 가장 많은 표를 가진 후보의 득표수를 구한다.
# 3. index()로 해당 후보의 인덱스를 찾아 표를 감소시킨다.
#
# 시간 복잡도: O(N + K * N)
# 공간 복잡도: O(N)

n = int(input())
arr = [int(input()) for _ in range(n)]

n1 = arr[0]
others = arr[1:]
cnt = 0

while others:
    max_vote = max(others)

    if n1 > max_vote:
        break

    idx = others.index(max_vote)
    others[idx] -= 1
    n1 += 1
    cnt += 1

print(cnt)