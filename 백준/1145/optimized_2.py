# [최적화 2] 최소공배수를 활용한 탐색
#
# 1. 세 수로 나누어떨어지는 가장 작은 자연수는
#    해당 세 수의 최소공배수이다.
# 2. 다섯 개의 수 중 세 개를 선택하는 모든 경우를 탐색한다.
# 3. 각 조합의 최소공배수 중 가장 작은 값을 선택한다.
#
# 자연수를 순차적으로 탐색할 필요 없이
# 총 10가지 조합만 탐색하면 된다.

from math import lcm

arr = list(map(int, input().split()))
answer = lcm(*arr)

for i in range(5):
    for j in range(i + 1, 5):
        for k in range(j + 1, 5):
            value = lcm(arr[i], arr[j], arr[k])
            answer = min(answer, value)

print(answer)