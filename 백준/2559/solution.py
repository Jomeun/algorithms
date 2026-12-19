n, k = map(int, input().split())

arr = list(map(int, input().split()))

prefix_sum = [0]
for i in range(0, n):
    x = prefix_sum[i] + arr[i]
    prefix_sum.append(x)

max_t = prefix_sum[k] - prefix_sum[0]
for i in range(0, n-k+1):
    t = prefix_sum[i+k] - prefix_sum[i]
    max_t = max(max_t, t)

print(max_t)
