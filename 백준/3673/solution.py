def answer(d, n, arr) -> int:
    prefix_sum = [0]
    for i in range(0, n):
        prefix_sum.append(prefix_sum[i]+arr[i])
    
    counts = {}
    for i in range(0, n+1):
        x = prefix_sum[i] % d
        counts[x] = counts.get(x,0)+1
    
    cnt = 0
    for i in range(n, -1, -1):
        x = prefix_sum[i] % d
        counts[x] -= 1
        cnt += counts[x]
        
        
    return cnt
        
        
    

c = int(input())

for _ in range(c):
    d, n = map(int,input().split())
    arr = list(map(int,input().split()))
    
    print(answer(d, n, arr))
