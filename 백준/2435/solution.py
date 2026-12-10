n, k = map(int, input().split())
arr = list(map(int, input().split()))

"""
자기기준으로 앞에 k번째꺼까지 다더해서 비교하면되는거아님?
"""
max_t = float("-inf")

for i in range(0, n-k+1):
    t = sum(arr[i:i+k])
    max_t = max(max_t, t)


print(max_t)
