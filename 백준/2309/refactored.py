# [리팩토링] 기존 완전탐색 방식 유지 및 코드 간소화
#
# 1. 리스트 컴프리헨션을 활용하여 입력 반복문을 제거한다.
# 2. sum()을 활용하여 전체 합계를 계산한다.
# 3. for-else를 활용하여 이중 반복문 탈출에 사용하던
#    플래그 변수(is_end)를 제거한다.
# 4. 가짜 난쟁이의 인덱스 대신 값을 저장하고,
#    remove()를 활용하여 별도의 정답 리스트 생성 없이 제거한다.
# 5. 리스트 언패킹(*)과 sep="\n"을 활용하여 출력 반복문을 제거한다.
#
# 알고리즘 자체는 변경하지 않고 가독성을 개선한다.
#
# 시간 복잡도: O(N²)
# 추가 공간 복잡도: O(1) (입력 배열 제외)
#
# 문제에서 정답이 반드시 존재하므로 fake는 항상 할당된다.

heights = [int(input()) for _ in range(9)]
total = sum(heights)

for i in range(9):
    for j in range(i+1, 9):
        if total - heights[i] - heights[j] == 100:
            fake = [heights[i], heights[j]]
            break
    else:
        continue
    break

heights.remove(fake[0])
heights.remove(fake[1])

heights.sort()
print(*heights, sep="\n")