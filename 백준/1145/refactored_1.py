# [리팩토링] 기존 완전탐색 방식 유지
#
# 1. 개별 변수 대신 리스트로 입력값을 관리한다.
# 2. 반복문을 활용하여 중복된 조건문을 제거한다.
# 3. 정답을 발견하면 바로 출력하고 반복문을 종료한다.

arr = list(map(int, input().split()))

for x in range(1, 1000000):
    cnt = 0

    for num in arr:
        if x % num == 0:
            cnt += 1

    if cnt >= 3:
        print(x)
        break