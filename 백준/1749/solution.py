n, m = map(int, input().split())

arr = []
for _ in range(n):
    x =list(map(int, input().split()))
    arr.append(x)
    
answer = arr[0][0]

for s in range(n):
    col_sum = [0] * m

    for e in range(s, n):
        for j in range(m):
            col_sum[j] += arr[e][j]

        cur = col_sum[0]
        answer = max(answer, cur)

        for j in range(1, m):
            cur = max(col_sum[j], cur + col_sum[j])
            answer = max(answer, cur)
        
print(answer)  
