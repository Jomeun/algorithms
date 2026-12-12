n, k = map(int, input().split())

arr = list(map(int, input().split()))

prefix_sum = [0]
for i in range(0,n):
    x = prefix_sum[i] + arr[i]
    prefix_sum.append(x)

cnt ={}
for i in range(1, n + 1):
    x = prefix_sum[i]
    cnt[x] = cnt.get(x, 0) + 1


count = 0
for i in range(1, n+1):
        count += cnt.get(prefix_sum[i-1]+k, 0)
        cnt[prefix_sum[i]] -= 1


print(count)
