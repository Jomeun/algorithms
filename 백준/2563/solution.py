n = int(input())

papers = []
for _ in range(n):
    x, y = map(int, input().split())
    papers.append([x,y])

arr = [[0] * 100 for _ in range(100)]

for cord in papers:
    for i in range(cord[0], cord[0]+10):
        for j in range(cord[1], cord[1]+10):
            arr[i][j] = 1

total = sum(sum(row) for row in arr)

print(total)
