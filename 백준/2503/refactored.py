# [리팩토링] 기존 완전탐색 방식 유지 및 코드 간소화
#
# 1. 질문에 사용된 숫자는 처음부터 문자열로 저장한다.
# 2. 리스트 언패킹을 활용하여 인덱스 접근을 제거한다.
# 3. 같은 위치의 숫자를 비교하여 스트라이크를 계산한다.
# 4. 일치하는 전체 숫자의 개수에서 스트라이크를 빼서
#    볼의 개수를 계산한다.
# 5. sum()을 활용하여 스트라이크와 볼 계산을 간소화한다.

n = int(input())

arr = []
for _ in range(n):
    num, s, b = input().split()
    arr.append([num, int(s), int(b)])

cnt = 0

for x in range(100, 1000):
    x_str = str(x)

    if '0' in x_str or len(set(x_str)) != 3:
        continue

    for num, s, b in arr:
        strike = sum(x_str[i] == num[i] for i in range(3))
        ball = sum(ch in num for ch in x_str) - strike

        if strike != s or ball != b:
            break
    else:
        cnt += 1

print(cnt)