# [최적화 1] 순열을 활용한 유효한 정답 후보 생성
#
# 기존 풀이는 100~999를 탐색하면서
# 0이 포함되거나 중복된 숫자가 있는 후보를 제거했다.
#
# 1. 1~9 중 중복 없이 3개의 숫자를 선택한다.
# 2. 순열을 활용하여 유효한 정답 후보만 생성한다.
# 3. 후보의 유효성을 검사하는 조건문을 제거한다.
#
# 후보 생성 횟수: 900 -> 504
# 실제 스트라이크 및 볼 검사 대상은 기존과 동일하다.

from itertools import permutations

n = int(input())

arr = []
for _ in range(n):
    num, s, b = input().split()
    arr.append([num, int(s), int(b)])

cnt = 0

for x in permutations("123456789", 3):
    for num, s, b in arr:
        strike = sum(x[i] == num[i] for i in range(3))
        ball = sum(ch in num for ch in x) - strike

        if strike != s or ball != b:
            break
    else:
        cnt += 1

print(cnt)