# [리팩토링] 순열과 사전 계산을 활용한 완전탐색
#
# 1. 순열을 활용하여 중복된 자릿수가 없는 숫자만 생성한다.
# 2. 한 자리 수부터 순서대로 생성하여 오름차순을 유지한다.
# 3. 0으로 시작하는 순열은 제외한다.
# 4. 입력의 최대 범위인 100만 개까지만 저장한다.
# 5. 사전 계산한 결과를 인덱스로 조회하여 중복 계산을 제거한다.
#
# 사전 계산 시간 복잡도: O(N × D)
# 테스트 케이스별 조회 시간 복잡도: O(1)
# 공간 복잡도: O(N)
# N: 저장할 숫자의 개수, D: 숫자의 최대 자릿수

from itertools import permutations

nums = []

for i in range(1, 11):
    for x in permutations("0123456789", i):
        if x[0] == '0':
            continue

        nums.append(int(''.join(x)))

        if len(nums) == 1000000:
            break
    else:
        continue
    break

while True:
    n = int(input())

    if n == 0:
        break

    print(nums[n - 1])