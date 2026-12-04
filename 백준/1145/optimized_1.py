# [최적화 1] 완전탐색 범위 축소
#
# 1. 세 번째로 작은 수보다 작은 값은 정답이 될 수 없다.
# 2. 가장 작은 세 수의 곱은 반드시 정답 후보가 된다.
# 3. 위 조건을 활용하여 탐색의 시작점과 상한을 제한한다.
#
# 알고리즘은 유지하면서 불필요한 탐색을 제거한다.

arr = list(map(int, input().split()))
arr.sort()

start = arr[2]
end = arr[0] * arr[1] * arr[2]

for x in range(start, end + 1):
    cnt = 0

    for num in arr:
        if x % num == 0:
            cnt += 1

    if cnt >= 3:
        print(x)
        break