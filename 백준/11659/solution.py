n, m = map(int, input().split())

arr = list(map(int, input().split()))

prefix_sum = [0]

for i in range(0, n):
    x = prefix_sum[i]+arr[i]
    prefix_sum.append(x)

for _ in range(m):
    s, e = map(int, input().split())
    answer = prefix_sum[e] - prefix_sum[s-1]
    
    
    
    print(answer)
    
    

