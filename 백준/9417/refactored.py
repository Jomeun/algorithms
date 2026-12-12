# [리팩토링] 불필요한 리스트 저장 및 정렬 제거
#
# 1. 테스트 케이스를 입력받는 즉시 처리한다.
# 2. 최대공약수를 별도의 리스트에 저장하지 않는다.
# 3. max()를 활용하여 최댓값만 갱신한다.
#
# 시간 복잡도: O(N² log V) (테스트 케이스당)
# 공간 복잡도: O(N)
# N: 숫자의 개수
# V: 숫자의 최댓값

from math import gcd

m = int(input())

for _ in range(m):
    nums = list(map(int, input().split()))
    max_gcd = 0

    for i in range(len(nums)):
        for j in range(i+1, len(nums)):
            max_gcd = max(max_gcd, gcd(nums[i], nums[j]))

    print(max_gcd)