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

num = []

for i in range(0, 15, 4):
    x = [row[i:i+3] for row in arr]
    num.append(x)

arr_2 = []

for p in range(4):
    available = []

    for d in range(10):
        possible = True

        for i in range(5):
            for j in range(3):
                if num[p][i][j] == "#" and digits[d][i][j] == ".":
                    possible = False
                    break

            if not possible:
                break

        if possible:
            available.append(d)

    arr_2.append(available)

times = []

for i in arr_2[0]:
    for j in arr_2[1]:
        for k in arr_2[2]:
            for l in arr_2[3]:
                h = i * 10 + j
                m = k * 10 + l

                if h < 24 and m < 60:
                    times.append(f"{i}{j}:{k}{l}")

print(min(times))
