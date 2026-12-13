# 개선 목적: 불필요한 입력 데이터 저장 제거 및 가독성 개선
#
# 변경 사항
# 1. 전체 문장을 배열에 저장하지 않고 입력 즉시 처리
# 2. 내장 타입인 str을 변수명으로 사용하지 않음
# 3. 모음 목록을 리스트 대신 문자열로 관리
#
# 시간 복잡도: O(N + T)
# - N: 전체 입력 문자 수
# - T: 입력 문장 수
#
# 공간 복잡도: O(L)
# - L: 가장 긴 입력 문장의 길이
# - 현재 입력 문자열을 제외한 추가 공간 복잡도: O(1)

vowels = "aeiouAEIOU"

while True:
    sentence = input()

    if sentence == '#':
        break

    cnt = 0

    for c in sentence:
        if c in vowels:
            cnt += 1

    print(cnt)