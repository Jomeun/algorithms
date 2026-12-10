# [리팩토링] 리스트 컴프리헨션 및 any() 활용
#
# 1. 리스트 컴프리헨션으로 숫자별 모양을 추출한다.
# 2. any()를 활용하여 불가능한 전구 상태가 존재하는지 확인한다.
# 3. 플래그 변수와 중첩 break를 제거한다.
# 4. 기존 시간 조합 탐색 방식은 유지한다.
#
# 시간 복잡도: O(1)
# 공간 복잡도: O(1)
# 입력 크기와 탐색 범위가 고정되어 있음

digits = [
    ["###", "#.#", "#.#", "#.#", "###"],
    ["..#", "..#", "..#", "..#", "..#"],
    ["###", "..#", "###", "#..", "###"],
    ["###", "..#", "###", "..#", "###"],
    ["#.#", "#.#", "###", "..#", "..#"],
    ["###", "#..", "###", "..#", "###"],
    ["###", "#..", "###", "#.#", "###"],
    ["###", "..#", "..#", "..#", "..#"],
    ["###", "#.#", "###", "#.#", "###"],
    ["###", "#.#", "###", "..#", "###"]
]

arr = [input() for _ in range(5)]

num = [
    [row[i:i+3] for row in arr]
    for i in range(0, 15, 4)
]

candidates = []

for p in range(4):
    available = []

    for d in range(10):
        impossible = any(
            num[p][i][j] == "#" and digits[d][i][j] == "."
            for i in range(5)
            for j in range(3)
        )

        if not impossible:
            available.append(d)

    candidates.append(available)

times = []

for i in candidates[0]:
    for j in candidates[1]:
        for k in candidates[2]:
            for l in candidates[3]:
                h = i * 10 + j
                m = k * 10 + l

                if h < 24 and m < 60:
                    times.append(f"{i}{j}:{k}{l}")

print(min(times))