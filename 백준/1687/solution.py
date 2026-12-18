n, m = map(int, input().split())

arr = []
for _ in range(n):
    x = list(map(int, input()))
    arr.append(x)

answer = 0

for s in range(0, n):
    col_sum = [0] * m
    
    for e in range(s, n):
        
        for j in range(0, m):
            col_sum[j] += arr[e][j]
        width = 0
        max_width = 0
        
        for w in col_sum:
            if(w == 0):
                width += 1
            else:
                width = 0
            max_width = max(width, max_width)
        height = e - s + 1
        answer = max(answer, max_width * height)

print(answer)
        
