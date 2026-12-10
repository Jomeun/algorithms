# [최적화 1] 시와 분을 독립적으로 탐색
#
# 1. 리스트 컴프리헨션으로 숫자별 모양을 추출한다.
# 2. any()로 불가능한 전구 상태를 검사한다.
# 3. 시와 분은 서로 영향을 주지 않으므로 독립적으로 탐색한다.
# 4. 가장 작은 유효한 값을 발견하면 탐색을 종료한다.
# 5. 가능한 시간 조합을 별도로 저장하지 않는다.
#
# 시간 복잡도: O(1)
# 공간 복잡도: O(1)
# 시간 조합 탐색 횟수: 최대 10,000회 -> 84회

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

# 숫자별 모양 분리
num = [
    [row[i:i+3] for row in arr]
    for i in range(0, 15, 4)
]

# 자릿수별 가능한 숫자 탐색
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

# 가장 작은 시 탐색
for h in range(24):
    if h // 10 in candidates[0] and h % 10 in candidates[1]:
        break

# 가장 작은 분 탐색
for m in range(60):
    if m // 10 in candidates[2] and m % 10 in candidates[3]:
        break

print(f"{h:02d}:{m:02d}")